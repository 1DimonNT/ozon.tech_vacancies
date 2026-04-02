import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from config.settings import settings
from utils.api_client import ApiClient


@pytest.fixture(scope="session")
def base_url():
    return settings.BASE_URL


@pytest.fixture(scope="session")
def api_client(base_url):
    return ApiClient(base_url, settings.TIMEOUT)


@pytest.fixture(scope="function")
def driver():
    options = Options()
    options.set_capability("browserName", "chrome")
    options.set_capability("browserVersion", "128.0")
    options.set_capability("selenoid:options", {"enableVNC": True, "enableVideo": True})
    options.add_argument("--window-size=1920,1080")

    driver = webdriver.Remote(
        command_executor="https://user1:1234@selenoid.autotests.cloud/wd/hub",
        options=options
    )
    yield driver
    allure.attach(driver.get_screenshot_as_png(), "screenshot", allure.attachment_type.PNG)
    driver.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        if "api_client" in item.fixturenames:
            api_client = item.funcargs["api_client"]
            if api_client.last_response:
                allure.attach(str(api_client.last_response.text), "response_body", allure.attachment_type.TEXT)
