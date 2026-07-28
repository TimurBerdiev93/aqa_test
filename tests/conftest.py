from pathlib import Path

import pytest


pytest_plugins = (
    "tests.fixtures.common_fixtures",
    "tests.fixtures.auth_fixtures",
    "tests.fixtures.admin_fixtures",
    "tests.fixtures.account_fixtures",
    "tests.fixtures.credit_fixtures",
    "tests.fixtures.db_session"
)


@pytest.hookimpl(tryfirst=True)
def pytest_configure(config: pytest.Config) -> None:
    report_dir = config.getoption("allure_report_dir")

    if report_dir:
        report_path = Path(report_dir)

        if not report_path.is_absolute():
            config.option.allure_report_dir = str(
                config.rootpath / report_path
            )
