import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options as FirefoxOptions

BASE_URL='http://localhost:5000'

def pytest_addoption(parser):
    # This adds a custom flag: --headless
    parser.addoption(
        "--headless", action="store_true", default=False, help="Run Firefox in headless mode"
    )

# This basically create a "setup" and "teardown" routine

@pytest.fixture
def browser(request):
    options = FirefoxOptions()

    # Check if the --headless flag was passed in the terminal
    if request.config.getoption("--headless"):
        options.add_argument("-headless")  # Newer syntax uses single dash or option method

    driver = webdriver.Firefox(options=options)
    yield driver
    driver.quit()

@pytest.fixture
def base_url():
    """Fixture to provide the base URL to tests."""
    return BASE_URL
