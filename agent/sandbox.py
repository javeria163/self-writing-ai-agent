import subprocess
import tempfile
import os

def run_code_in_sandbox(code: str, tests: str) -> dict:
    with tempfile.TemporaryDirectory() as tmpdir:
        # Write solution file
        solution_path = os.path.join(tmpdir, "solution.py")
        with open(solution_path, "w") as f:
            f.write(code)

        # Write test file
        test_path = os.path.join(tmpdir, "test_solution.py")
        with open(test_path, "w") as f:
            f.write("from solution import *\n\n")
            f.write(tests)

        # Debug: print what we're testing
        print(f"\n--- CODE ---\n{code[:200]}")
        print(f"\n--- TESTS ---\n{tests[:200]}")

        # Run pytest
        result = subprocess.run(
            ["python", "-m", "pytest", test_path, "-v", "--tb=long"],
            capture_output=True,
            text=True,
            cwd=tmpdir
        )

        passed = result.returncode == 0
        output = result.stdout + result.stderr

        return {
            "passed": passed,
            "output": output
        }