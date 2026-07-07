import subprocess

result = subprocess.run(
    [
        "python",
        "generated_tests/agent_generated_test.py"
    ],
    capture_output=True,
    text=True
)

with open(
    "reports/execution_report.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write("STDOUT:\n")
    file.write(result.stdout)

    file.write("\n\nSTDERR:\n")
    file.write(result.stderr)

print("Execution report saved.")