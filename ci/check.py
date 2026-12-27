"""Run a test suite (default tests/); annotate each failure on the application line that raised it."""
import os
import sys
import traceback
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE = os.path.join(ROOT, "src")
TESTS = os.path.join(ROOT, "tests")
sys.path.insert(0, SOURCE)


def relative(path):
    return os.path.relpath(os.path.abspath(path), ROOT).replace(os.sep, "/")


def location(err):
    """The deepest frame inside src/ (the code under test), else the failing test frame."""
    frames = traceback.extract_tb(err[2])
    for frame in reversed(frames):
        if os.path.abspath(frame.filename).startswith(SOURCE + os.sep):
            return relative(frame.filename), frame.lineno
    return relative(frames[-1].filename), frames[-1].lineno


class AnnotatingResult(unittest.TextTestResult):
    """Prints a GitHub annotation on the exact source line of every failure."""

    def addFailure(self, test, err):
        super().addFailure(test, err)
        self._annotate(test, err)

    def addError(self, test, err):
        super().addError(test, err)
        self._annotate(test, err)

    def _annotate(self, test, err):
        path, line = location(err)
        message = (str(err[1]).splitlines() or [err[0].__name__])[0]
        print(f"::error file={path},line={line},title={test.id()}::{message}", flush=True)


if __name__ == "__main__":
    start = os.path.join(ROOT, sys.argv[1]) if len(sys.argv) > 1 else TESTS
    suite = unittest.defaultTestLoader.discover(start)
    runner = unittest.TextTestRunner(verbosity=2, resultclass=AnnotatingResult)
    sys.exit(0 if runner.run(suite).wasSuccessful() else 1)
