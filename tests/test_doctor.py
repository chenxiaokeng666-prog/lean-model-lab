"""Tests for the model-free `lean-model-lab doctor` environment preflight."""
from __future__ import annotations

import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

from lean_model_lab.cli import main

ROOT = Path(__file__).resolve().parents[1]


class DoctorCliTests(unittest.TestCase):
    def _run(self, argv: list[str]) -> tuple[int, str, str]:
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = main(argv)
        return code, out.getvalue(), err.getvalue()

    def test_doctor_json_passes_on_valid_checkout(self) -> None:
        code, stdout, stderr = self._run(['doctor', '--root', str(ROOT), '--json'])
        self.assertEqual(code, 0, stderr)
        report = json.loads(stdout)
        self.assertEqual(report['status'], 'OK')
        self.assertFalse(report['execution_performed'])
        self.assertFalse(report['network_accessed'])
        self.assertEqual(report['checks']['python']['status'], 'OK')
        self.assertEqual(report['checks']['workspace']['status'], 'OK')
        self.assertEqual(report['checks']['workload']['status'], 'OK')
        self.assertIn(report['checks']['disk']['status'], {'OK', 'UNAVAILABLE'})
        self.assertIn(report['checks']['memory']['status'], {'OK', 'UNAVAILABLE'})
        for name in ('llama_server', 'torch', 'mlx'):
            self.assertIn(report['optional_backends'][name]['status'], {'AVAILABLE', 'NOT_INSTALLED'})

    def test_doctor_text_output_passes_on_valid_checkout(self) -> None:
        code, stdout, stderr = self._run(['doctor', '--root', str(ROOT)])
        self.assertEqual(code, 0, stderr)
        self.assertIn('Lean Model Lab doctor: OK', stdout)
        self.assertIn('python:', stdout)
        self.assertIn('workspace:', stdout)

    def test_doctor_fails_outside_valid_workspace(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            code, stdout, _ = self._run(['doctor', '--root', tmp, '--json'])
            self.assertEqual(code, 2)
            report = json.loads(stdout)
            self.assertEqual(report['status'], 'FAIL')
            self.assertEqual(report['checks']['workspace']['status'], 'FAIL')

    def test_doctor_rejects_a_different_workload_at_the_frozen_v1_path(self) -> None:
        from lean_model_lab.workloads import make_workload_v2
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'WORKSPACE.json').write_text((ROOT / 'WORKSPACE.json').read_text())
            (root / 'workloads').mkdir()
            (root / 'workloads' / 'synthetic-key-copy-v1.json').write_text(json.dumps(make_workload_v2()))
            code, stdout, _ = self._run(['doctor', '--root', tmp, '--json'])
        self.assertEqual(code, 2)
        self.assertEqual(json.loads(stdout)['checks']['workload']['status'], 'FAIL')

    def test_doctor_fails_on_unsupported_python_version(self) -> None:
        from lean_model_lab import doctor
        with patch.object(doctor, '_python_version_tuple', return_value=(3, 11, 9)):
            code, stdout, _ = self._run(['doctor', '--root', str(ROOT), '--json'])
        self.assertEqual(code, 2)
        report = json.loads(stdout)
        self.assertEqual(report['status'], 'FAIL')
        self.assertEqual(report['checks']['python']['status'], 'FAIL')

    def test_doctor_marks_missing_optional_backends_without_failing(self) -> None:
        from lean_model_lab import doctor
        with (
            patch.object(doctor.shutil, 'which', return_value=None),
            patch.object(doctor.importlib.util, 'find_spec', return_value=None),
        ):
            code, stdout, _ = self._run(['doctor', '--root', str(ROOT), '--json'])
        self.assertEqual(code, 0)
        report = json.loads(stdout)
        self.assertEqual(report['status'], 'OK')
        for name in ('llama_server', 'torch', 'mlx'):
            self.assertEqual(report['optional_backends'][name]['status'], 'NOT_INSTALLED')


if __name__ == '__main__':
    unittest.main()
