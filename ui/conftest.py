import pytest
import shutil
from playwright.sync_api import sync_playwright
from ui.pages.login_page import LoginPage
from pathlib import Path


@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as playwright:
        yield playwright


@pytest.fixture(scope="session")
def browser(playwright_instance):
    browser = playwright_instance.chromium.launch(headless=True)
    yield browser
    browser.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    setattr(item, f"rep_{report.when}", report)


@pytest.fixture(scope="function")
def page(browser, request):
    artifact_dir = Path("test-results") / request.node.name  # имя текущего pytest-теста
    artifact_dir.mkdir(parents=True, exist_ok=True)

    context = browser.new_context(record_video_dir=str(artifact_dir))
    context.tracing.start(
        screenshots=True,
        snapshots=True,
        sources=True
    )

    page = context.new_page()
    yield page

    test_failed = (
            hasattr(request.node, "rep_call")
            and request.node.rep_call.failed
    )

    if test_failed:
        page.screenshot(
            path=str(artifact_dir / "screenshot.png"),
            full_page=True
        )

        context.tracing.stop(
            path=str(artifact_dir / "trace.zip")
        )
    else:
        context.tracing.stop()

    context.close()

    if not test_failed:
        shutil.rmtree(artifact_dir, ignore_errors=True)


@pytest.fixture(scope="function")
def authenticated_page(page):
    login_page = LoginPage(page)
    login_page.open_page()
    login_page.login("standard_user", "secret_sauce")
    return page
