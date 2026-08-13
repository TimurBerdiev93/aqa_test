from pathlib import Path

import pytest


DESTRUCTIVE_SKIP_REASON = (
    "destructive test: use --run-destructive "
    "on an isolated test environment"
)


pytest_plugins = (
    "fixtures.common_fixtures",
    "fixtures.auth_fixtures",
    "fixtures.admin_fixtures",
    "fixtures.account_fixtures",
    "fixtures.credit_fixtures",
    "fixtures.db_fixtures",
    "fixtures.api_manager_fixtures",
)


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption(
        "--run-destructive",
        action="store_true",
        default=False,
        help="Run destructive tests against an isolated test environment",
    )


def pytest_collection_modifyitems(
    config: pytest.Config,
    items: list[pytest.Item],
) -> None:
    if config.getoption("run_destructive"):
        return

    skip_destructive = pytest.mark.skip(reason=DESTRUCTIVE_SKIP_REASON)

    for item in items:
        if "destructive" in item.keywords:
            item.add_marker(skip_destructive)


@pytest.hookimpl(tryfirst=True)
def pytest_configure(config: pytest.Config) -> None:
    report_dir = config.getoption("allure_report_dir")

    if report_dir:
        report_path = Path(report_dir)

        if not report_path.is_absolute():
            config.option.allure_report_dir = str(
                config.rootpath / report_path
            )
