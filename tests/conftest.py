import pytest
import os
from datetime import datetime

BASE_URL = "http://www.ciscokidband.com"


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # Execute all other hooks to obtain the report object
    outcome = yield
    report = outcome.get_result()

    # Only act on actual test execution failures
    if report.when == "call" and report.failed:
        page = item.funcargs.get("page", None)
        if page:
            os.makedirs("screenshots", exist_ok=True)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            test_name = item.name.replace("/", "_")
            file_path = f"screenshots/{test_name}_{timestamp}.png"

            page.screenshot(path=file_path, full_page=True)
            print(f"\n📸 Screenshot saved: {file_path}")
