import time
import pytest
from selenium import webdriver
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.edge.options import Options as EdgeOptions

from ConfigFiles.read_config import get_timeout, is_headless, get_dashboard_url
from Base.set_token import skip_login
from Base.basepage import Base


@pytest.fixture(scope='class')
def setup(request):
    timeout = get_timeout()
    headless = is_headless()

    options = EdgeOptions()
    if headless:
        options.add_argument("--headless=new")
        options.add_argument("--disable-gpu")

    # Use system-installed msedgedriver (no WebDriverManager)
    driver = webdriver.Edge(
        service=EdgeService(),  # no path needed
        options=options
    )

    driver.maximize_window()
    driver.implicitly_wait(timeout)

    # --- Login with Cookies ---
    skip_login(driver)

    # Go to dashboard after setting cookies
    dashboard_url = get_dashboard_url()
    driver.get(dashboard_url)

    # Example: take a screenshot
    b = Base(driver)
    b.take_screenshot('log', 'testname')
    time.sleep(3)

    request.cls.driver = driver
    yield
    driver.quit()


@pytest.fixture(scope='function')
def testcase_name(request):
    return request.node.name
