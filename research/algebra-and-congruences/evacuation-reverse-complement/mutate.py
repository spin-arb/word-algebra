"""Run each mutant of log.md (M1-M5) on reduced ranges; each must fail some check."""
import importlib
import io
import contextlib
import sys

sys.path.insert(0, __import__("os").path.dirname(__file__))
MUTANTS = [("M1", "larger"), ("M2", "label_k"), ("M3", "plain_rev"), ("M4", "std_rl"), ("M5", "always_up")]
all_caught = True
for name, key in MUTANTS:
    import check
    importlib.reload(check)
    check.MUT[key] = True
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        res = check.main()
    failed = [k for k, v in res.items() if not v]
    print(f"{name} ({key}): caught by {', '.join(failed) if failed else 'NOTHING'}")
    all_caught &= bool(failed)
print("all mutants caught" if all_caught else "SOME MUTANT SURVIVED")
