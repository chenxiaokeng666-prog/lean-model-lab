"""Model-free environment and workspace preflight checks (`lean-model-lab doctor`)."""
from __future__ import annotations

import importlib.util
import json
import platform
import shutil
import sys
from pathlib import Path
from typing import Any

from . import __version__
from .contracts import ContractError, digest, read_json, validate_workload

MIN_PYTHON = (3, 12)
EXPECTED_WORKSPACE = {'project': 'lean-model-lab', 'schema_version': 1}


def _python_version_tuple() -> tuple[int, int, int]:
    info = sys.version_info
    return (info.major, info.minor, info.micro)


def _check_python() -> dict[str, Any]:
    ver = _python_version_tuple()
    ok = ver[:2] >= MIN_PYTHON
    return {
        'status': 'OK' if ok else 'FAIL',
        'version': f'{ver[0]}.{ver[1]}.{ver[2]}',
        'minimum': f'{MIN_PYTHON[0]}.{MIN_PYTHON[1]}',
        'platform': platform.platform(),
    }


def _check_workspace(root: Path) -> dict[str, Any]:
    marker = root / 'WORKSPACE.json'
    if not marker.exists() and not marker.is_symlink():
        return {'status': 'FAIL', 'path': str(root), 'error': 'WORKSPACE.json not found'}
    if marker.is_symlink():
        return {'status': 'FAIL', 'path': str(root), 'error': 'WORKSPACE.json must not be a symlink'}
    if not marker.is_file():
        return {'status': 'FAIL', 'path': str(root), 'error': 'WORKSPACE.json is not a regular file'}
    try:
        value = json.loads(marker.read_text(encoding='utf-8'))
    except (OSError, ValueError) as exc:
        return {'status': 'FAIL', 'path': str(root), 'error': f'invalid WORKSPACE.json: {exc}'}
    if value != EXPECTED_WORKSPACE:
        return {'status': 'FAIL', 'path': str(root), 'error': 'WORKSPACE.json project or schema_version mismatch'}
    return {'status': 'OK', 'path': str(root)}


def _check_workload(root: Path) -> dict[str, Any]:
    workload_path = root / 'workloads' / 'synthetic-key-copy-v1.json'
    if not workload_path.is_file() or workload_path.is_symlink():
        return {'status': 'FAIL', 'path': str(workload_path), 'error': 'frozen synthetic workload missing or symlinked'}
    try:
        value = read_json(workload_path)
        # The v1 path holds only the frozen v1 contract; v2/v3 payloads validate
        # under their own schemas and must not pass as the frozen workload.
        if type(value) is not dict or value.get('schema_version') != 1:
            raise ContractError('frozen synthetic workload must be schema_version 1')
        workload = validate_workload(value)
    except (ContractError, OSError, ValueError) as exc:
        return {'status': 'FAIL', 'path': str(workload_path), 'error': str(exc)}
    return {
        'status': 'OK',
        'path': str(workload_path),
        'requests': len(workload['requests']),
        'workload_sha256': digest(workload),
    }


def _check_disk(root: Path) -> dict[str, Any]:
    try:
        usage = shutil.disk_usage(root)
    except OSError as exc:
        return {'status': 'UNAVAILABLE', 'reason': str(exc)}
    return {
        'status': 'OK',
        'total_bytes': usage.total,
        'free_bytes': usage.free,
    }


def _check_memory() -> dict[str, Any]:
    meminfo = Path('/proc/meminfo')
    if not meminfo.is_file():
        return {'status': 'UNAVAILABLE', 'reason': '/proc/meminfo not present on this platform'}
    parsed: dict[str, int] = {}
    try:
        for line in meminfo.read_text(encoding='utf-8').splitlines():
            if ':' not in line:
                continue
            key, rest = line.split(':', 1)
            if key in ('MemTotal', 'MemAvailable'):
                parts = rest.strip().split()
                if parts and parts[0].isdigit():
                    parsed[key] = int(parts[0]) * 1024
    except OSError as exc:
        return {'status': 'UNAVAILABLE', 'reason': str(exc)}
    if 'MemTotal' not in parsed:
        return {'status': 'UNAVAILABLE', 'reason': 'MemTotal missing from /proc/meminfo'}
    result: dict[str, Any] = {'status': 'OK', 'total_bytes': parsed['MemTotal']}
    if 'MemAvailable' in parsed:
        result['available_bytes'] = parsed['MemAvailable']
    return result


def _probe_optional_backends() -> dict[str, dict[str, Any]]:
    llama = shutil.which('llama-server')
    backends: dict[str, dict[str, Any]] = {
        'llama_server': {
            'status': 'AVAILABLE' if llama else 'NOT_INSTALLED',
            'path': llama,
        }
    }
    for pkg in ('torch', 'mlx'):
        spec = importlib.util.find_spec(pkg)
        backends[pkg] = {
            'status': 'AVAILABLE' if spec is not None else 'NOT_INSTALLED',
        }
    return backends


def run_doctor(root: Path | None = None) -> dict[str, Any]:
    """Run model-free environment and workspace preflight checks."""
    resolved = (root if root is not None else Path.cwd()).resolve()
    checks = {
        'python': _check_python(),
        'workspace': _check_workspace(resolved),
        'workload': _check_workload(resolved),
        'disk': _check_disk(resolved),
        'memory': _check_memory(),
    }
    required_ok = all(checks[name]['status'] == 'OK' for name in ('python', 'workspace', 'workload'))
    return {
        'schema_version': 1,
        'version': __version__,
        'status': 'OK' if required_ok else 'FAIL',
        'execution_performed': False,
        'network_accessed': False,
        'scope': 'Environment preflight only; no model weights downloaded or executed.',
        'checks': checks,
        'optional_backends': _probe_optional_backends(),
    }


def format_doctor_report(report: dict[str, Any]) -> str:
    """Format a doctor report as concise human-readable text."""
    lines = [f"Lean Model Lab doctor: {report['status']} (v{report['version']})"]
    for name, info in report['checks'].items():
        detail = info.get('error') or info.get('reason') or info.get('version') or info.get('path') or ''
        suffix = f' ({detail})' if detail else ''
        lines.append(f"  {name}: {info['status']}{suffix}")
    lines.append('Optional backends (not required for model-free workflows):')
    for name, info in report['optional_backends'].items():
        lines.append(f"  {name}: {info['status']}")
    return '\n'.join(lines)
