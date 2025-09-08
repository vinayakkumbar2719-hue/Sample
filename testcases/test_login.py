import pytest
from Utilities import Utils
from Pages.vendors import Vendors


@pytest.mark.usefixtures('setup')
@pytest.mark.usefixtures('testcase_name')
class Test_login:

    log = Utils.get_logger('dashboard', 'dashboard')

    def test_login(self, testcase_name):
        v = Vendors(self.driver)
        tc_name = testcase_name
        tc_data = {
            'name': Utils.get_required_data(tc_name, 'Vendor_name'),
            'id': Utils.get_required_data(tc_name, 'Vendor_id')
        }
        assert v.add_vendor_details(tc_data), 'Vendor creation failed'
        self.log.info(f'{tc_name} Logged in successfully')
