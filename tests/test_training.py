"""Tests for the deterministic stdlib-only tiny-LM reference trainer (Q-006)."""
from __future__ import annotations

import copy
import io
import itertools
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

from lean_model_lab import training
from lean_model_lab.cli import main
from lean_model_lab.contracts import ContractError, digest


def recipe(**changes) -> dict:
    value = training.make_training_recipe()
    for path, new in changes.items():
        target = value
        *parents, leaf = path.split('__')
        for name in parents:
            target = target[name]
        target[leaf] = new
    return value


class RecipeContractTests(unittest.TestCase):
    def test_default_recipe_is_valid_and_stable(self) -> None:
        first = training.make_training_recipe()
        self.assertEqual(training.validate_training_recipe(first), first)
        self.assertEqual(digest(first), digest(training.make_training_recipe()))
        self.assertEqual(first['schema_version'], 1)

    def test_validation_rejects_malformed_recipes(self) -> None:
        cases = {
            'missing seed': lambda r: r.pop('seed'),
            'boolean seed': lambda r: r.__setitem__('seed', True),
            'unknown field': lambda r: r.__setitem__('extra', 1),
            'zero steps': lambda r: r['budget'].__setitem__('max_steps', 0),
            'zero batch': lambda r: r['budget'].__setitem__('batch_size', 0),
            'zero wall budget': lambda r: r['budget'].__setitem__('max_wall_seconds', 0),
            'zero eval interval': lambda r: r['budget'].__setitem__('eval_interval', 0),
            'unknown optimizer': lambda r: r.__setitem__('optimizer', {'name': 'lion', 'learning_rate': 0.1}),
            'unhashable optimizer name': lambda r: r['optimizer'].__setitem__('name', []),
            'sgd with adam fields': lambda r: r.__setitem__('optimizer', {**r['optimizer'], 'name': 'sgd'}),
            'non-positive learning rate': lambda r: r['optimizer'].__setitem__('learning_rate', 0.0),
            'non-finite learning rate': lambda r: r['optimizer'].__setitem__('learning_rate', float('inf')),
            'unknown model family': lambda r: r['model'].__setitem__('family', 'transformer'),
            'overlapping split': lambda r: r['data']['validation'].__setitem__('start', r['data']['train']['end'] - 1),
            'validation beyond corpus': lambda r: r['data']['validation'].__setitem__('end', len(r['data']['corpus']) + 1),
            'empty validation window': lambda r: r['data']['validation'].__setitem__(
                'end', r['data']['validation']['start'] + r['model']['context']),
        }
        for name, mutate in cases.items():
            with self.subTest(name):
                value = training.make_training_recipe()
                mutate(value)
                with self.assertRaises(ContractError):
                    training.validate_training_recipe(value)

    def test_validation_rejects_validation_text_copied_into_train_segment(self) -> None:
        value = training.make_training_recipe()
        data = value['data']
        held_out = data['corpus'][data['validation']['start']:data['validation']['end']]
        train = data['corpus'][data['train']['start']:data['train']['end']]
        corpus = train[:len(train) - len(held_out)] + held_out + held_out
        data['corpus'] = corpus
        data['train'] = {'start': 0, 'end': len(train)}
        data['validation'] = {'start': len(train), 'end': len(corpus)}
        with self.assertRaisesRegex(ContractError, 'validation text'):
            training.validate_training_recipe(value)

    def test_validation_rejects_held_out_windows_all_seen_in_training(self) -> None:
        value = training.make_training_recipe()
        value['data'] = {'corpus': 'abcdexbcdef' + 'abcdef', 'train': {'start': 0, 'end': 11},
                         'validation': {'start': 11, 'end': 17}}
        with self.assertRaisesRegex(ContractError, 'validation text'):
            training.validate_training_recipe(value)
        value['data']['corpus'] = 'abcdexbcdef' + 'abcdfe'
        training.validate_training_recipe(value)

    def test_validation_rejects_characters_unseen_in_training(self) -> None:
        value = training.make_training_recipe()
        data = value['data']
        end = data['validation']['end']
        data['corpus'] = data['corpus'][:end - 1] + '#' + data['corpus'][end:]
        with self.assertRaisesRegex(ContractError, 'unseen'):
            training.validate_training_recipe(value)


class TrainerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.default_run = training.run_training(training.make_training_recipe())

    def test_default_run_learns_within_budget(self) -> None:
        run = self.default_run
        self.assertEqual(run['status'], 'COMPLETED')
        self.assertLess(run['final_validation_loss'], run['initial_validation_loss'])
        self.assertEqual(run['accounting']['steps_completed'], run['recipe']['budget']['max_steps'])
        self.assertLess(run['accounting']['total_ns'], 5_000_000_000)

    def test_repeated_runs_with_same_seed_are_identical(self) -> None:
        again = training.run_training(training.make_training_recipe())
        self.assertEqual(again['weights_digest'], self.default_run['weights_digest'])
        self.assertEqual(again['curve_digest'], self.default_run['curve_digest'])
        self.assertEqual([s['train_loss'] for s in again['steps']],
                         [s['train_loss'] for s in self.default_run['steps']])

    def test_different_seed_changes_weights(self) -> None:
        other = training.run_training(recipe(seed=7))
        self.assertNotEqual(other['weights_digest'], self.default_run['weights_digest'])

    def test_every_step_and_evaluation_is_accounted(self) -> None:
        run = self.default_run
        budget = run['recipe']['budget']
        self.assertEqual([s['step'] for s in run['steps']], list(range(1, budget['max_steps'] + 1)))
        for step in run['steps']:
            self.assertTrue(step['finite'])
            self.assertEqual(step['tokens'], budget['batch_size'])
            self.assertGreaterEqual(step['train_ns'], 0)
        eval_steps = [e['step'] for e in run['evaluations']]
        self.assertEqual(eval_steps[0], 0)
        self.assertEqual(eval_steps[-1], budget['max_steps'])
        self.assertTrue(all(e['step'] % budget['eval_interval'] == 0 or e['step'] == budget['max_steps']
                            for e in run['evaluations']))
        accounting = run['accounting']
        self.assertEqual(accounting['tokens_trained'], budget['max_steps'] * budget['batch_size'])
        self.assertEqual(accounting['train_ns'], sum(s['train_ns'] for s in run['steps']))
        self.assertEqual(accounting['eval_ns'], sum(e['eval_ns'] for e in run['evaluations']))
        self.assertGreaterEqual(accounting['total_ns'],
                                accounting['setup_ns'] + accounting['train_ns'] + accounting['eval_ns'])
        self.assertEqual(run['recipe_digest'], digest(run['recipe']))
        json.dumps(run, allow_nan=False)

    def test_backprop_matches_finite_differences(self) -> None:
        # A broken gradient can still lower the loss; check every tensor numerically.
        import random
        shape = (5, 2, 3, 4)
        params = training._init_params(random.Random(1), shape)
        batch = [((0, 1), 2), ((3, 4), 0), ((2, 2), 4)]
        grads: dict = {}
        training._train_step(params, grads, batch, shape)
        eps = 1e-6
        for name in training.PARAMETERS:
            for index in range(len(params[name])):
                original = params[name][index]
                params[name][index] = original + eps
                plus = training._train_step(params, {}, batch, shape)
                params[name][index] = original - eps
                minus = training._train_step(params, {}, batch, shape)
                params[name][index] = original
                with self.subTest(name=name, index=index):
                    self.assertAlmostEqual(grads[name][index], (plus - minus) / (2 * eps), places=6)

    def test_sgd_optimizer_runs_and_differs_from_adamw(self) -> None:
        run = training.run_training(recipe(optimizer={'name': 'sgd', 'learning_rate': 0.5}))
        self.assertIn(run['status'], {'COMPLETED', 'NONCONVERGENT'})
        self.assertNotEqual(run['weights_digest'], self.default_run['weights_digest'])

    def test_non_finite_step_is_recorded_and_stops_training(self) -> None:
        original = training._train_step
        calls = itertools.count(1)

        def poisoned(*args, **kwargs):
            loss = original(*args, **kwargs)
            return float('nan') if next(calls) == 3 else loss

        with patch.object(training, '_train_step', poisoned):
            run = training.run_training(training.make_training_recipe())
        self.assertEqual(run['status'], 'FAILED')
        self.assertEqual(len(run['steps']), 3)
        self.assertFalse(run['steps'][-1]['finite'])
        self.assertIsNone(run['steps'][-1]['train_loss'])
        self.assertEqual(run['accounting']['steps_completed'], 2)
        self.assertIsNone(run['final_validation_loss'])
        json.dumps(run, allow_nan=False)

    def test_wall_budget_exhaustion_is_reported(self) -> None:
        ticks = itertools.count(0, 1_000_000_000)
        with patch.object(training, '_now_ns', lambda: next(ticks)):
            run = training.run_training(recipe(budget__max_wall_seconds=10))
        self.assertEqual(run['status'], 'BUDGET_EXHAUSTED')
        self.assertLess(run['accounting']['steps_completed'], run['recipe']['budget']['max_steps'])
        self.assertIsNotNone(run['final_validation_loss'])

    def test_no_improvement_is_nonconvergent(self) -> None:
        with patch.object(training, '_validation_loss', lambda params, examples, shape: 2.0):
            run = training.run_training(training.make_training_recipe())
        self.assertEqual(run['status'], 'NONCONVERGENT')


class TrainCliTests(unittest.TestCase):
    def _run(self, argv: list[str]) -> tuple[int, str, str]:
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = main(argv)
        return code, out.getvalue(), err.getvalue()

    def test_create_validate_run_and_no_clobber(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            recipe_path = Path(tmp) / 'recipe.json'
            output = Path(tmp) / 'run.json'
            self.assertEqual(self._run(['train', 'create-recipe', '--output', str(recipe_path)])[0], 0)
            code, stdout, _ = self._run(['train', 'validate-recipe', str(recipe_path)])
            self.assertEqual(code, 0)
            self.assertEqual(json.loads(stdout)['recipe_digest'], digest(json.loads(recipe_path.read_text())))
            code, stdout, stderr = self._run(['train', 'run', '--recipe', str(recipe_path), '--output', str(output)])
            self.assertEqual(code, 0, stderr)
            summary = json.loads(stdout)
            self.assertEqual(summary['status'], 'COMPLETED')
            self.assertEqual(json.loads(output.read_text())['weights_digest'], summary['weights_digest'])
            code, _, stderr = self._run(['train', 'run', '--recipe', str(recipe_path), '--output', str(output)])
            self.assertEqual(code, 2)

    def test_invalid_recipe_exits_two(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'recipe.json'
            bad = copy.deepcopy(training.make_training_recipe())
            del bad['seed']
            path.write_text(json.dumps(bad))
            code, _, stderr = self._run(['train', 'validate-recipe', str(path)])
            self.assertEqual(code, 2)
            self.assertIn('seed', stderr)


if __name__ == '__main__':
    unittest.main()
