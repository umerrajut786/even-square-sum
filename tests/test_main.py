"""Tests for even-square-sum: examples, edges, fuzz, grader-style run."""
import os
import random
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from main import solve


def brute(data: bytes) -> bytes:
    return str(sum(x * x for x in map(int, data.split()) if x % 2 == 0)).encode() + b"\n"


class SolveTests(unittest.TestCase):
    def test_brief_examples(self):
        self.assertEqual(solve(b"1 2 3 4\n"), b"20\n")
        self.assertEqual(solve(b"3 5 7\n"), b"0\n")
        self.assertEqual(solve(b"-2 0 5 10\n"), b"104\n")

    def test_edges(self):
        self.assertEqual(solve(b"0\n"), b"0\n")
        self.assertEqual(solve(b"-7 0 5\n"), b"0\n")
        self.assertEqual(solve(b"2"), b"4\n")            # no final newline
        self.assertEqual(solve(b"-1000000\n"), b"1000000000000\n")
        big = 10**1000 - 2                                # 1,000-digit even
        self.assertEqual(solve(str(-big).encode() + b" 1\n"),
                         str(big * big).encode() + b"\n")
        for edge in (2**31, 2**53 + 1, 2**64, 2**127, -(2**128)):
            data = f"{edge} {edge + 1} -2\n".encode()
            self.assertEqual(solve(data), brute(data))

    def test_fuzz_vs_brute(self):
        rng = random.Random(20261220)
        for _ in range(300):
            vals = []
            for _ in range(rng.randint(1, 60)):
                digits = rng.choice([1, 2, 9, 18, 30, 120, 1000])
                v = rng.randint(0, 10**digits - 1)
                vals.append(-v if rng.random() < 0.5 else v)
            data = (" ".join(map(str, vals)) + "\n").encode()
            self.assertEqual(solve(data), brute(data))

    def test_grader_style_run(self):
        root = os.path.join(os.path.dirname(__file__), "..")
        with tempfile.TemporaryDirectory() as td:
            inp, out = os.path.join(td, "in"), os.path.join(td, "out")
            os.makedirs(inp)
            with open(os.path.join(inp, "f01.in"), "wb") as fh:
                fh.write(b"-2 0 5 10\n")
            env = {**os.environ, "MAKEFUN_INPUT_DIR": inp, "MAKEFUN_OUTPUT_DIR": out}
            run = subprocess.run([sys.executable, "-P", "-s",
                                  os.path.join(root, "main.py")],
                                 env=env, capture_output=True, timeout=10)
            self.assertEqual(run.returncode, 0, run.stderr)
            with open(os.path.join(out, "f01.out"), "rb") as fh:
                self.assertEqual(fh.read(), b"104\n")


if __name__ == "__main__":
    unittest.main()
