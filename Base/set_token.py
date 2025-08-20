from ConfigFiles.read_config import (
    get_role,
    get_dashboard_url,
    get_token,
    get_user_role,
    get_permission
)
from urllib.parse import urlparse
import time

def skip_login(driver):
    dashboard_url = get_dashboard_url()
    parsed_url = urlparse(dashboard_url)
    domain = parsed_url.hostname

    # print(f"Opening base domain: {dashboard_url}")
    driver.get(f"{parsed_url.scheme}://{domain}")  # Visit base domain only

    cookies = [
        {'name': 'asc_user', 'value': get_user_role(), 'domain': domain, 'path': '/'},
        {'name': 'asc_token', 'value': get_token(), 'domain': domain, 'path': '/'},
        {'name': 'asc_permission', 'value': get_permission(), 'domain': domain, 'path': '/'},
        {'name': 'asc_role', 'value': get_role(), 'domain': domain, 'path': '/'},
        {'name': 'automation', 'value': 'true', 'domain': domain, 'path': '/'}
    ]

    for cookie in cookies:
        try:
            driver.add_cookie(cookie)
        except Exception as e:
            ...
            # print(f"Failed to add cookie: {cookie['name']} -> {e}")

    # Short delay to ensure cookies are set
    time.sleep(1)
