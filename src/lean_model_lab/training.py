"""Deterministic stdlib-only tiny character-level language-model trainer.

A training recipe is an immutable, versioned contract: the corpus text, disjoint
train and validation ranges, model shape, optimizer and budget. A run records
every optimizer step, every held-out evaluation and the setup, training and
evaluation wall time; failed and non-finite steps stay in the ledger. This is a
pure-Python CPU reference for small mechanism tests (the first rung of the
training ladder), not an LLM quality claim.
"""
from __future__ import annotations

import copy
import math
import random
import time
from typing import Any

from . import __version__
from .contracts import ContractError, digest, integer, keys

RECIPE_KIND = 'lean-model-lab.training-recipe'
RUN_KIND = 'lean-model-lab.training-run'
MODEL_FAMILY = 'char-mlp-v1'
STATUSES = ('COMPLETED', 'NONCONVERGENT', 'BUDGET_EXHAUSTED', 'FAILED')
PARAMETERS = ('embedding', 'w1', 'b1', 'w2', 'b2')
MAX_CORPUS_CHARS = 1_000_000
DEFAULT_SEED = 20261208
SCOPE = ('Pure-Python CPU reference trainer for small mechanism tests on the recipe corpus; '
         'no weights downloaded, no network; not an LLM quality claim.')

_RECIPE_KEYS = {'schema_version', 'kind', 'seed', 'data', 'model', 'optimizer', 'budget'}
_OPTIMIZER_KEYS = {
    'sgd': {'name', 'learning_rate'},
    'adamw': {'name', 'learning_rate', 'beta1', 'beta2', 'epsilon', 'weight_decay'},
}


def _now_ns() -> int:
    return time.monotonic_ns()


def _number(value: Any, minimum: float, maximum: float, label: str, *, open_minimum: bool = False,
            open_maximum: bool = False) -> None:
    if type(value) not in (int, float) or not math.isfinite(value):
        raise ContractError(f'{label} must be a finite number')
    low_ok = value > minimum if open_minimum else value >= minimum
    high_ok = value < maximum if open_maximum else value <= maximum
    if not (low_ok and high_ok):
        raise ContractError(f'{label} is outside its allowed range')


def _default_corpus() -> str:
    rng = random.Random(DEFAULT_SEED)
    subjects = ('the river', 'a stone', 'the cloud', 'a field', 'the tree', 'a path', 'the light', 'the water')
    verbs = ('carries', 'holds', 'follows', 'meets', 'crosses', 'warms')
    objects = ('the stone', 'a cloud', 'the field', 'a tree', 'the path', 'the light', 'the river')
    return ' '.join(f'{rng.choice(subjects)} {rng.choice(verbs)} {rng.choice(objects)}.' for _ in range(80))


def make_training_recipe() -> dict:
    """Return the default tiny fixture: a seeded synthetic corpus split 80/20."""
    corpus = _default_corpus()
    split = len(corpus) * 4 // 5
    return {
        'schema_version': 1,
        'kind': RECIPE_KIND,
        'seed': DEFAULT_SEED,
        'data': {'corpus': corpus, 'train': {'start': 0, 'end': split},
                 'validation': {'start': split, 'end': len(corpus)}},
        'model': {'family': MODEL_FAMILY, 'context': 3, 'embedding': 8, 'hidden': 24},
        'optimizer': {'name': 'adamw', 'learning_rate': 0.02, 'beta1': 0.9, 'beta2': 0.999,
                      'epsilon': 1e-8, 'weight_decay': 0.01},
        'budget': {'max_steps': 120, 'batch_size': 8, 'eval_interval': 30, 'max_wall_seconds': 60},
    }


def _range(value: Any, corpus_length: int, label: str) -> tuple[int, int]:
    keys(value, {'start', 'end'}, label)
    integer(value['start'], 0, corpus_length, f'{label}.start')
    integer(value['end'], 0, corpus_length, f'{label}.end')
    if value['end'] <= value['start']:
        raise ContractError(f'{label} must be a non-empty range within the corpus')
    return value['start'], value['end']


def validate_training_recipe(value: Any) -> dict:
    """Validate a training recipe and return it unchanged."""
    keys(value, _RECIPE_KEYS, 'training recipe')
    integer(value['schema_version'], 1, 1, 'schema_version')
    if value['kind'] != RECIPE_KIND:
        raise ContractError(f'kind must be {RECIPE_KIND}')
    integer(value['seed'], 0, 2**32 - 1, 'seed')

    model = value['model']
    keys(model, {'family', 'context', 'embedding', 'hidden'}, 'model')
    if model['family'] != MODEL_FAMILY:
        raise ContractError(f'model.family must be {MODEL_FAMILY}')
    integer(model['context'], 1, 16, 'model.context')
    integer(model['embedding'], 1, 64, 'model.embedding')
    integer(model['hidden'], 1, 256, 'model.hidden')

    data = value['data']
    keys(data, {'corpus', 'train', 'validation'}, 'data')
    corpus = data['corpus']
    if type(corpus) is not str or not 1 <= len(corpus) <= MAX_CORPUS_CHARS:
        raise ContractError(f'data.corpus must be a string of 1..{MAX_CORPUS_CHARS} characters')
    train_start, train_end = _range(data['train'], len(corpus), 'data.train')
    val_start, val_end = _range(data['validation'], len(corpus), 'data.validation')
    if train_start < val_end and val_start < train_end:
        raise ContractError('data.train and data.validation ranges overlap')
    for label, (start, end) in (('data.train', (train_start, train_end)),
                                ('data.validation', (val_start, val_end))):
        if end - start < model['context'] + 1:
            raise ContractError(f'{label} is shorter than one context window plus a target')
    train_text = corpus[train_start:train_end]
    validation_text = corpus[val_start:val_end]
    window = model['context'] + 1
    train_windows = {train_text[i:i + window] for i in range(len(train_text) - window + 1)}
    if all(validation_text[i:i + window] in train_windows for i in range(len(validation_text) - window + 1)):
        raise ContractError('validation text leaks training data: every held-out context-plus-target '
                            'window also occurs in the train segment')
    unseen = sorted(set(validation_text) - set(train_text))
    if unseen:
        raise ContractError(f'validation characters unseen in training: {unseen!r}')

    optimizer = value['optimizer']
    if not isinstance(optimizer, dict) or type(optimizer.get('name')) is not str \
            or optimizer['name'] not in _OPTIMIZER_KEYS:
        raise ContractError(f'optimizer.name must be one of {sorted(_OPTIMIZER_KEYS)}')
    keys(optimizer, _OPTIMIZER_KEYS[optimizer['name']], 'optimizer')
    _number(optimizer['learning_rate'], 0, 10, 'optimizer.learning_rate', open_minimum=True)
    if optimizer['name'] == 'adamw':
        _number(optimizer['beta1'], 0, 1, 'optimizer.beta1', open_maximum=True)
        _number(optimizer['beta2'], 0, 1, 'optimizer.beta2', open_maximum=True)
        _number(optimizer['epsilon'], 0, 1, 'optimizer.epsilon', open_minimum=True)
        _number(optimizer['weight_decay'], 0, 1, 'optimizer.weight_decay')

    budget = value['budget']
    keys(budget, {'max_steps', 'batch_size', 'eval_interval', 'max_wall_seconds'}, 'budget')
    integer(budget['max_steps'], 1, 10_000_000, 'budget.max_steps')
    integer(budget['batch_size'], 1, 65_536, 'budget.batch_size')
    integer(budget['eval_interval'], 1, 10_000_000, 'budget.eval_interval')
    _number(budget['max_wall_seconds'], 0, 7 * 24 * 3600, 'budget.max_wall_seconds', open_minimum=True)
    return value


def _examples(text: str, index: dict[str, int], context: int) -> list[tuple[tuple[int, ...], int]]:
    ids = [index[ch] for ch in text]
    return [(tuple(ids[i:i + context]), ids[i + context]) for i in range(len(ids) - context)]


def _init_params(rng: random.Random, shape: tuple[int, int, int, int]) -> dict[str, list[float]]:
    vocab, context, embed, hidden = shape

    def uniform(count: int, fan_in: int) -> list[float]:
        bound = 1 / math.sqrt(fan_in)
        return [rng.uniform(-bound, bound) for _ in range(count)]

    return {
        'embedding': uniform(vocab * embed, 1),
        'w1': uniform(context * embed * hidden, context * embed),
        'b1': [0.0] * hidden,
        'w2': uniform(hidden * vocab, hidden),
        'b2': [0.0] * vocab,
    }


def _forward(params: dict[str, list[float]], context_ids: tuple[int, ...],
             shape: tuple[int, int, int, int]) -> tuple[list[float], list[float], list[float], list[float], float]:
    """Return inputs, hidden activations, logits, probabilities and log-sum-exp."""
    vocab, _, embed, hidden = shape
    emb, w1, w2 = params['embedding'], params['w1'], params['w2']
    x: list[float] = []
    for token in context_ids:
        x.extend(emb[token * embed:(token + 1) * embed])
    pre = list(params['b1'])
    for i, xi in enumerate(x):
        row = i * hidden
        pre = [p + xi * w for p, w in zip(pre, w1[row:row + hidden])]
    h = [math.tanh(v) for v in pre]
    logits = list(params['b2'])
    for j, hj in enumerate(h):
        row = j * vocab
        logits = [l + hj * w for l, w in zip(logits, w2[row:row + vocab])]
    top = max(logits)
    exps = [math.exp(l - top) for l in logits]
    total = sum(exps)
    probs = [e / total for e in exps]
    return x, h, logits, probs, top + math.log(total)


def _train_step(params: dict[str, list[float]], grads: dict[str, list[float]],
                batch: list[tuple[tuple[int, ...], int]], shape: tuple[int, int, int, int]) -> float:
    """Accumulate mean-batch gradients into ``grads`` and return the mean batch loss."""
    vocab, _, embed, hidden = shape
    for name in PARAMETERS:
        grads[name] = [0.0] * len(params[name])
    w1, w2 = params['w1'], params['w2']
    g_emb, g_w1, g_b1, g_w2, g_b2 = (grads[name] for name in PARAMETERS)
    scale = 1 / len(batch)
    loss = 0.0
    try:
        for context_ids, target in batch:
            x, h, logits, probs, lse = _forward(params, context_ids, shape)
            loss += lse - logits[target]
            d_logits = [p * scale for p in probs]
            d_logits[target] -= scale
            g_b2[:] = [g + d for g, d in zip(g_b2, d_logits)]
            d_h = []
            for j, hj in enumerate(h):
                row = j * vocab
                g_w2[row:row + vocab] = [g + hj * d for g, d in zip(g_w2[row:row + vocab], d_logits)]
                d_h.append(sum(w * d for w, d in zip(w2[row:row + vocab], d_logits)))
            d_pre = [d * (1 - hj * hj) for d, hj in zip(d_h, h)]
            g_b1[:] = [g + d for g, d in zip(g_b1, d_pre)]
            for i, xi in enumerate(x):
                row = i * hidden
                g_w1[row:row + hidden] = [g + xi * d for g, d in zip(g_w1[row:row + hidden], d_pre)]
                d_x = sum(w * d for w, d in zip(w1[row:row + hidden], d_pre))
                token = context_ids[i // embed]
                g_emb[token * embed + i % embed] += d_x
    except (OverflowError, ValueError, ZeroDivisionError):
        return math.nan
    return loss * scale


def _validation_loss(params: dict[str, list[float]], examples: list[tuple[tuple[int, ...], int]],
                     shape: tuple[int, int, int, int]) -> float:
    total = 0.0
    try:
        for context_ids, target in examples:
            _, _, logits, _, lse = _forward(params, context_ids, shape)
            total += lse - logits[target]
    except (OverflowError, ValueError, ZeroDivisionError):
        return math.nan
    return total / len(examples)


class _Optimizer:
    def __init__(self, config: dict, params: dict[str, list[float]]) -> None:
        self.config = config
        self.step = 0
        if config['name'] == 'adamw':
            self.m = {name: [0.0] * len(values) for name, values in params.items()}
            self.v = {name: [0.0] * len(values) for name, values in params.items()}

    def update(self, params: dict[str, list[float]], grads: dict[str, list[float]]) -> None:
        config = self.config
        lr = config['learning_rate']
        self.step += 1
        if config['name'] == 'sgd':
            for name in PARAMETERS:
                params[name][:] = [w - lr * g for w, g in zip(params[name], grads[name])]
            return
        beta1, beta2, eps, decay = config['beta1'], config['beta2'], config['epsilon'], config['weight_decay']
        correction1 = 1 - beta1 ** self.step
        correction2 = 1 - beta2 ** self.step
        for name in PARAMETERS:
            m, v = self.m[name], self.v[name]
            m[:] = [beta1 * a + (1 - beta1) * g for a, g in zip(m, grads[name])]
            v[:] = [beta2 * b + (1 - beta2) * g * g for b, g in zip(v, grads[name])]
            # Decoupled weight decay (AdamW), applied to every parameter tensor.
            params[name][:] = [w - lr * ((a / correction1) / (math.sqrt(b / correction2) + eps) + decay * w)
                               for w, a, b in zip(params[name], m, v)]


def _finite(value: Any) -> bool:
    return type(value) is float and math.isfinite(value)


def run_training(recipe: dict) -> dict:
    """Train the recipe's model and return the complete run ledger.

    Statuses: COMPLETED (every step ran and the final held-out loss beat the
    initial one), NONCONVERGENT (every step ran without held-out improvement),
    BUDGET_EXHAUSTED (wall budget reached before max_steps; the final held-out
    evaluation still runs and is costed), FAILED (a non-finite train or held-out
    loss; the failing step is recorded and training stops).
    """
    started = _now_ns()
    recipe = copy.deepcopy(validate_training_recipe(recipe))
    data, model, budget = recipe['data'], recipe['model'], recipe['budget']
    corpus = data['corpus']
    train_text = corpus[data['train']['start']:data['train']['end']]
    validation_text = corpus[data['validation']['start']:data['validation']['end']]
    vocabulary = sorted(set(train_text))
    index = {ch: i for i, ch in enumerate(vocabulary)}
    shape = (len(vocabulary), model['context'], model['embedding'], model['hidden'])
    train_examples = _examples(train_text, index, model['context'])
    validation_examples = _examples(validation_text, index, model['context'])
    rng = random.Random(recipe['seed'])
    params = _init_params(rng, shape)
    grads: dict[str, list[float]] = {}
    optimizer = _Optimizer(recipe['optimizer'], params)
    deadline = started + int(budget['max_wall_seconds'] * 1_000_000_000)
    setup_ns = _now_ns() - started

    steps: list[dict] = []
    evaluations: list[dict] = []

    def evaluate(step: int) -> float | None:
        begin = _now_ns()
        loss = _validation_loss(params, validation_examples, shape)
        finite = _finite(loss)
        evaluations.append({'step': step, 'validation_loss': loss if finite else None, 'finite': finite,
                            'examples': len(validation_examples), 'eval_ns': _now_ns() - begin})
        return loss if finite else None

    status: str | None = None
    reason = ''
    completed = 0
    initial = evaluate(0)
    if initial is None:
        status, reason = 'FAILED', 'non-finite validation loss before training'
    for step in range(1, budget['max_steps'] + 1):
        if status is not None:
            break
        if _now_ns() >= deadline:
            status = 'BUDGET_EXHAUSTED'
            reason = f"wall budget of {budget['max_wall_seconds']} s reached after {completed} steps"
            break
        begin = _now_ns()
        batch = [train_examples[rng.randrange(len(train_examples))] for _ in range(budget['batch_size'])]
        loss = _train_step(params, grads, batch, shape)
        finite = _finite(loss)
        if finite:
            optimizer.update(params, grads)
        steps.append({'step': step, 'train_loss': loss if finite else None, 'finite': finite,
                      'tokens': budget['batch_size'], 'train_ns': _now_ns() - begin})
        if not finite:
            status, reason = 'FAILED', f'non-finite training loss at step {step}'
            break
        completed = step
        if (step % budget['eval_interval'] == 0 or step == budget['max_steps']) and evaluate(step) is None:
            status, reason = 'FAILED', f'non-finite validation loss at step {step}'

    final: float | None = None
    if status != 'FAILED':
        final = evaluations[-1]['validation_loss'] if evaluations[-1]['step'] == completed else evaluate(completed)
        if final is None:
            status, reason = 'FAILED', f'non-finite validation loss at step {completed}'
        elif status is None:
            if final < initial:
                status, reason = 'COMPLETED', 'all steps ran and held-out loss improved'
            else:
                status, reason = 'NONCONVERGENT', 'all steps ran without held-out improvement'

    weights_finite = all(math.isfinite(w) for name in PARAMETERS for w in params[name])
    curve_digest = digest({'steps': [[s['step'], s['train_loss']] for s in steps],
                           'evaluations': [[e['step'], e['validation_loss']] for e in evaluations]})
    weights_digest = digest({name: params[name] for name in PARAMETERS}) if weights_finite else None
    recipe_digest = digest(recipe)
    train_ns = sum(s['train_ns'] for s in steps)
    eval_ns = sum(e['eval_ns'] for e in evaluations)
    total_ns = _now_ns() - started
    return {
        'schema_version': 1,
        'kind': RUN_KIND,
        'version': __version__,
        'scope': SCOPE,
        'recipe': recipe,
        'recipe_digest': recipe_digest,
        'status': status,
        'status_reason': reason,
        'model': {'family': model['family'], 'vocabulary': ''.join(vocabulary),
                  'parameters': sum(len(params[name]) for name in PARAMETERS)},
        'initial_validation_loss': initial,
        'final_validation_loss': final,
        'steps': steps,
        'evaluations': evaluations,
        'accounting': {
            'steps_completed': completed,
            'steps_attempted': len(steps),
            'tokens_trained': completed * budget['batch_size'],
            'train_examples': len(train_examples),
            'validation_examples': len(validation_examples),
            'setup_ns': setup_ns,
            'train_ns': train_ns,
            'eval_ns': eval_ns,
            'total_ns': total_ns,
        },
        'curve_digest': curve_digest,
        'weights_digest': weights_digest,
    }
