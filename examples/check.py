"""Compare command-line output with an independent case table."""
from collections import Counter
from itertools import product
from pathlib import Path
import subprocess
import sys
import tempfile


def oracle(case):
    lower = {"YY": (1, "RELEASE"),
             "UN": (2, "HOLD"), "NU": (2, "HOLD"), "NN": (2, "HOLD"),
             "NY": (2, "HOLD"), "YN": (2, "HOLD")}.get(case[:2])
    # Bits correspond to positive manual acceptance, rejection and damage.
    high = ("", "HOLD", "HOLD", "HOLD", "RELEASE", "CONFLICT", "CONFLICT", "CONFLICT")
    pattern = int("".join("1" if c == "Y" else "0" for c in case[2:]), 2)
    lower_ids = [str(lower[0])] if lower else []
    higher_ids = [str(i) for i, bit in ((3, 4), (4, 2), (5, 1)) if pattern & bit]
    action, level = (high[pattern], 2) if pattern else (lower[1], 1) if lower else ("REVIEW", 0)
    return f"{action} {level} {','.join(lower_ids + higher_ids) or '-'}"


def main():
    here = Path(__file__).resolve().parent
    cases = ["".join(c) for c in product("UNY", repeat=5)]
    want = [oracle(c) for c in cases]
    wire = "\n".join(cases) + "\n"
    with tempfile.TemporaryDirectory() as tmp:
        bin_path = str(Path(tmp) / "decision")
        subprocess.run(["rustc", "--edition=2021", "-D", "warnings", str(here / "decision.rs"),
                        "-o", bin_path], check=True)
        for argv in ([sys.executable, str(here / "decision.py")], [bin_path]):
            got = subprocess.run(argv, input=wire, text=True, capture_output=True, check=True)
            assert got.stdout == "\n".join(want) + "\n", argv
            for invalid in ("UNY\n", "UNYXN\n", "\n"):
                bad = subprocess.run(argv, input=invalid, text=True, capture_output=True)
                assert bad.returncode and not bad.stdout, (argv, invalid)
    print(f"passed {len(cases)} cases; {dict(Counter(w.split()[0] for w in want))}")


if __name__ == "__main__":
    main()
