import os
import sys
import subprocess
import time

from pathlib import Path


root = Path(__file__).resolve().parents[1]

folders = [
    "linear_algebra",
    "calculus",
    "probability_statistics",
    "machine_learning",
    "information_theory"
]

files = []

for folder in folders:
    files.extend(sorted((root / folder).glob("*.py")))

env = os.environ.copy()
env["MPLBACKEND"] = "Agg"

passed = []
failed = []
timed_out = []

timeout = 60

start = time.perf_counter()

for file in files:

    name = file.relative_to(root)

    try:

        result = subprocess.run(
            [sys.executable, str(file)],
            cwd=root,
            env=env,
            capture_output=True,
            text=True,
            timeout=timeout,
            errors="replace"
        )

        if result.returncode == 0:

            passed.append(name)

            print(f"[PASS] {name}", flush=True)

        else:

            failed.append(name)

            print(f"[FAIL] {name}", flush=True)

            print(result.stderr)

    except subprocess.TimeoutExpired:

        timed_out.append(name)

        print(f"[TIMEOUT] {name}", flush=True)


end = time.perf_counter()

print("\n" + "=" * 60)

print("RUNTIME VERIFICATION SUMMARY")

print("=" * 60)

print(f"Total projects : {len(files)}")
print(f"Passed         : {len(passed)}")
print(f"Failed         : {len(failed)}")
print(f"Timed out      : {len(timed_out)}")
print(f"Execution time : {end - start:.2f} seconds")

if failed:

    print("\nFailed projects:")

    for file in failed:
        print(file)

if timed_out:

    print("\nTimed-out projects:")

    for file in timed_out:
        print(file)

sys.exit(1 if failed or timed_out else 0)