
import csv
import re
import os
from pathlib import Path

import pytest


PROJECT_ROOT = Path(__file__).resolve().parents[1]

RESULTS_DIR = PROJECT_ROOT / "results" / "raw_data"

RESULTS_FILE = RESULTS_DIR / os.getenv(
    "MTRA_RESULTS_FILE",
    "repeated_results.csv"
)

FAULT_RESULTS_FILE = RESULTS_DIR / os.getenv(
    "MTRA_FAULT_RESULTS_FILE",
    "fault_detection_results.csv"
)

RESILIENCE_RESULTS_FILE = RESULTS_DIR / os.getenv(
    "MTRA_RESILIENCE_RESULTS_FILE",
    "resilience_results.csv"
)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    if report.when != "call":
        return

    node_id = report.nodeid

    # Test aracını belirle
    if "selenium_tests" in node_id:
        tool = "Selenium"

    elif "playwright_tests" in node_id:
        tool = "Playwright"

    else:
        return

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    # DAYANIKLILIK TESTLERİ
    if "test_server_delay" in node_id:

        params = getattr(item, "callspec", None)

        scenario = (
            params.params.get(
                "scenario",
                params.params.get("delay_seconds", "unknown")
            )
            if params else "unknown"
        )

        result = (
            "COMPLETED" if report.passed
            else "NOT_COMPLETED"
        )

        file_exists = RESILIENCE_RESULTS_FILE.exists()

        with open(
            RESILIENCE_RESULTS_FILE,
            "a",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            if not file_exists:
                writer.writerow([
                    "tool",
                    "scenario",
                    "result",
                    "status",
                    "duration_seconds"
                ])

            writer.writerow([
                tool,
                scenario,
                result,
                report.outcome.upper(),
                round(report.duration, 4)
            ])

        return

    # HATA ENJEKSİYONU TESTLERİ
    if "test_fault_detection" in node_id:

        params = getattr(item, "callspec", None)

        fault_mode = (
            params.params.get("fault_mode", "unknown")
            if params else "unknown"
        )

        detection_result = (
            "DETECTED" if report.passed else "NOT_DETECTED"
        )

        file_exists = FAULT_RESULTS_FILE.exists()

        with open(
            FAULT_RESULTS_FILE,
            "a",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            if not file_exists:
                writer.writerow([
                    "tool",
                    "fault_mode",
                    "detection_result",
                    "status",
                    "duration_seconds"
                ])

            writer.writerow([
                tool,
                fault_mode,
                detection_result,
                report.outcome.upper(),
                round(report.duration, 4)
            ])

        return

    # DİĞER TESTLER
    if "test_login_errors" in node_id:
        scenario = "negative_inputs"
    else:
        scenario = "normal"

    match = re.search(r"\[(\d+)-(\d+)\]", node_id)
    run_number = match.group(1) if match else "1"

    file_exists = RESULTS_FILE.exists()

    with open(
        RESULTS_FILE,
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "tool",
                "test_name",
                "scenario",
                "run_number",
                "status",
                "duration_seconds"
            ])

        writer.writerow([
            tool,
            item.name,
            scenario,
            run_number,
            report.outcome.upper(),
            round(report.duration, 4)
        ])
