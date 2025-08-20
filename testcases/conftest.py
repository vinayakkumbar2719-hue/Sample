import time

import pytest
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium import webdriver
from ConfigFiles.read_config import get_browser, get_base_url, get_timeout, is_headless, get_dashboard_url
from Base.set_token import skip_login
from Utilities.Utils import get_logger
from Base.basepage import Base



# pagename='setup'
# folder='dash'
#
# log=get_logger(folder,pagename)
@pytest.fixture(scope='class')
def setup(request):
    browser = get_browser()
    timeout = get_timeout()
    headless = is_headless()




    service = Service("/usr/local/bin/msedgedriver")  # getting access to a Edgedriver
    options = EdgeOptions()
    if headless:
        options.add_argument("--headless=new")
        options.add_argument("--disable-gpu")

    if browser == "edge":
        driver = webdriver.Edge(options=options, service=service)
    else:
        raise Exception(f"Unsupported browser: {browser}")


    driver.maximize_window()
    driver.implicitly_wait(timeout)
    # --- Login with Cookies ---
    skip_login(driver)

    # Go to dashboard after setting cookies
    dashboard_url = get_dashboard_url()
    driver.get(dashboard_url)
    b=Base(driver)
    b.take_screenshot('log','testname')
    time.sleep(10)
    request.cls.driver = driver
    yield
    driver.quit()



@pytest.fixture(scope='function')
def testcase_name(request):
    return request.node.name