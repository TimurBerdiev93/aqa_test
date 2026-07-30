from pathlib import Path

import pytest


pytest_plugins = (
    "fixtures.common_fixtures",
    "fixtures.auth_fixtures",
    "fixtures.admin_fixtures",
    "fixtures.account_fixtures",
    "fixtures.credit_fixtures",
    "fixtures.db_session",
    "fixtures.api_manager_fixtures"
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
