import os
import signal
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class RunCommand(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.directory = Path(tmp.name)

    def invoke(self, source, *options):
        script = Path(__file__).with_name("run-command.py")
        return subprocess.run(
            [sys.executable, script, *options, "--", sys.executable, "-c", source],
            check=False,
            capture_output=True,
            text=True,
            env={**os.environ, "TMPDIR": str(self.directory)},
        )

    def test_lossless_short_output_removes_log(self):
        result = self.invoke(r"print('done\r\nnext')")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "done\nnext\n")
        self.assertEqual(list(self.directory.iterdir()), [])

    def test_lossy_short_preview_keeps_raw_bytes(self):
        for raw, preview in [(b"error\rOK\n", "OK\n"), (b"\xff", "�"), (b"\r", "")]:
            with self.subTest(raw=raw):
                result = self.invoke(
                    f"import os; os.write(1, {raw!r})", "--match", "error"
                )
                self.assertEqual(result.returncode, 0)
                self.assertEqual(result.stdout, preview)
                self.assertNotIn("empty", result.stderr.split())
                self.assertIn("matches=0", result.stderr)
                (log,) = self.directory.iterdir()
                self.assertIn(str(log), result.stderr)
                self.assertEqual(log.read_bytes(), raw)
                log.unlink()

    def test_long_progress_keeps_raw_log_even_when_final_line_fits(self):
        result = self.invoke(r"print('step\r' * 100 + 'done')", "--limit", "50")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "done\n")
        (log,) = self.directory.iterdir()
        self.assertIn(str(log), result.stderr)
        self.assertEqual(log.read_bytes(), b"step\r" * 100 + b"done\n")

    def test_middle_diagnostic_keeps_original_streams_and_failure(self):
        result = self.invoke(
            r"""
import os
os.write(1, b'begin\r' + b'a\n' * 7000)
os.write(2, b'error: bad input\n  --> file.rs:2:4\n')
os.write(1, b'z\n' * 7000)
raise SystemExit(23)
"""
        )
        self.assertEqual(result.returncode, 23)
        self.assertIn("error: bad input\n  --> file.rs:2:4\n", result.stdout)
        self.assertLessEqual(len(result.stdout), 12000)
        (log,) = self.directory.iterdir()
        self.assertIn(str(log), result.stderr)
        self.assertEqual(log.stat().st_mode & 0o077, 0)
        self.assertEqual(
            log.read_bytes(),
            b"begin\r"
            + b"a\n" * 7000
            + b"error: bad input\n  --> file.rs:2:4\n"
            + b"z\n" * 7000,
        )

    def test_explicit_pattern_finds_benchmark_in_long_line(self):
        result = self.invoke(
            "print('x' * 100000 + 'p95=89' + 'y' * 100000)",
            "--limit",
            "60",
            "--match",
            r"p95=\d+",
        )
        self.assertEqual(result.returncode, 0)
        self.assertIn("p95=89", result.stdout)
        self.assertLessEqual(len(result.stdout), 60)

    def test_no_match_shows_both_ends(self):
        result = self.invoke(
            "print('begin' + 'x' * 100000 + 'end')",
            "--limit",
            "60",
            "--match",
            "missing",
        )
        self.assertEqual(result.returncode, 0)
        self.assertIn("matches=0", result.stderr)
        self.assertTrue(result.stdout.startswith("begin"))
        self.assertTrue(result.stdout.endswith("end\n"))
        self.assertLessEqual(len(result.stdout), 60)

    def test_silent_command_preserves_signal(self):
        result = self.invoke("import os, signal; os.kill(os.getpid(), signal.SIGTERM)")
        self.assertEqual(result.returncode, -signal.SIGTERM)
        self.assertEqual(result.stdout, "")
        self.assertIn("empty", result.stderr)
        self.assertEqual(list(self.directory.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
