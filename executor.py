import subprocess
import sys
from pathlib import Path
from datetime import datetime

from ai.failure_analyzer import analyze_failure


def execute_test(
    test_file,
    report_file="reports/execution_report.txt"
):

    test_path = Path(test_file)
    report_path = Path(report_file)

    report_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    print("\n========================================")
    print("       EXECUTING GENERATED TEST")
    print("========================================")

    print(
        f"Test File: {test_path}"
    )

    try:

        result = subprocess.run(
            [
                sys.executable,
                str(test_path)
            ],
            capture_output=True,
            text=True,
            timeout=120
        )

        stdout = result.stdout.strip()
        stderr = result.stderr.strip()

        passed = (
            result.returncode == 0
        )

        timestamp = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        # ============================================
        # BUILD EXECUTION REPORT
        # ============================================

        report = []

        report.append(
            "========================================"
        )

        report.append(
            "       AI QA AGENT EXECUTION REPORT"
        )

        report.append(
            "========================================"
        )

        report.append(
            f"Timestamp: {timestamp}"
        )

        report.append(
            f"Test File: {test_path}"
        )

        report.append(
            f"Exit Code: {result.returncode}"
        )

        report.append(
            f"Status: {'PASS' if passed else 'FAIL'}"
        )

        report.append("")

        if stdout:

            report.append(
                "========== TEST OUTPUT =========="
            )

            report.append(
                stdout
            )

            report.append("")

        if stderr:

            report.append(
                "========== ERROR OUTPUT =========="
            )

            report.append(
                stderr
            )

            report.append("")

        report.append(
            "========================================"
        )

        # ============================================
        # SAVE EXECUTION REPORT
        # ============================================

        with open(
            report_path,
            "w",
            encoding="utf-8"
        ) as report_file:

            report_file.write(
                "\n".join(report)
            )

        # ============================================
        # TEST PASSED / FAILED
        # ============================================

        if passed:

            print("\nTEST PASSED")
            print(f"Execution report saved to: {report_path}")

            return True, stdout

        # TEST FAILED
        print("\n❌ TEST FAILED")

        print(
            "\nTest Output:"
        )

        print(
            stdout
        )

        # ============================================
        # FAILURE ANALYSIS
        # ============================================

        print(
            "\n🤖 Sending failure to AI for analysis..."
        )

        screenshot_path = ""

        # Try to find screenshot path from test output
        for line in stdout.splitlines():

            if line.startswith("SCREENSHOT:"):

                screenshot_path = (
                    line.replace(
                        "SCREENSHOT:",
                        ""
                    ).strip()
                )

                break

        # ============================================
        # AI FAILURE ANALYSIS
        # ============================================

        try:

            analysis = analyze_failure(
                failure_output=(
                    stdout +
                    "\n" +
                    stderr
                ),
                page_text=stdout,
                screenshot_path=screenshot_path
            )

            analysis_file = Path(
                "reports/ai_failure_analysis.txt"
            )

            analysis_file.parent.mkdir(
                parents=True,
                exist_ok=True
            )

            with open(
                analysis_file,
                "w",
                encoding="utf-8"
            ) as file:

                file.write(
                    analysis
                )

            print(
                "\n========== AI FAILURE ANALYSIS =========="
            )

            print(
                analysis
            )

            print(
                "=========================================="
            )

            print(
                f"\n🤖 AI analysis saved to: {analysis_file}"
            )

        except Exception as ai_error:

            print(
                "\n❌ AI failure analysis failed."
            )

            print(
                f"Reason: {ai_error}"
            )

        # ============================================
        # FINAL FAILURE STATUS
        # ============================================

        print(
            f"\n📄 Execution report saved to: {report_path}"
        )

        print(
            "\n❌ AI QA TEST EXECUTION FAILED!"
        )

        print(
            "The generated test was created successfully,"
            " but the actual browser test failed."
        )

        return False, "TEST FAILED"

    except subprocess.TimeoutExpired as e:

        print("\n❌ TEST TIMEOUT")

        return False, str(e)

    except Exception as e:

        print("\n❌ EXECUTION ERROR")
        print(f"Reason: {e}")

        return False, str(e)