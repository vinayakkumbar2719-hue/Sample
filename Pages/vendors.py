import time

from selenium.webdriver import ActionChains

from Base.basepage import Base
from Utilities import Utils

# locators
side_bar_xapth="(//div[contains(@class,'sidebar')])[1]"
Vendors_side_bar_xpath = "//span[.='Vendors']"
title_vendors_xpath = "//h1[.='Vendors']"
Add_vendor_button_xpath = "//button[.='Add Vendor']"
Vendor_name_n='name'
law_firm_type_id='is_vendor_type_1'
service_provider_type_id='is_vendor_type_2'
vendor_status_active_id='is_status_active'
vendor_status_inavtive_id='is_status_deactivated'


modulename = 'Vendors'
class Vendors(Base):
    log = Utils.get_logger('logs', 'Vendors')

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver



    def verify_login(self):
        self.log.info('Verifying whether user is logged in')
        dash_title=self.driver.title
        if 'Dashboard' in dash_title:
            self.log.info('User is logged in successfully')
            return True
        else:
            return False

    def click_on_vendors(self):
        self.log.info('Clicking on vendors')
        # self.wait_till_element_is_clickable('xpath',"//span[.='Vendors']")
        self.find_element_by_xpath(Vendors_side_bar_xpath).click()
        self.log.info('clicked on vendors')

    def Verify_the_title_vendors(self):
        self.log.info('Verifying the page title')
        try:
            if 'Vendors' in self.verify_page():
                self.log.info('Verified page title')
                return True

            else:
                return 'Title verification failed'
        except:
            raise BaseException



    def click_on_add_vendor(self):
        self.log.info('Clicking on add vendor button')
        button = self.find_element_by_xpath(Add_vendor_button_xpath)
        button.click()
        self.log.info('Clicked on Add vendor button')




#     Create vendor
    def verify_page_Add_vendor(self):
        self.log.info('Verifying the page title')
        try:
            if 'Add Vendor' in self.verify_page():
                self.log.info('Verified page title')
                return True

            else:
                return 'Title verification failed'
        except:
            raise BaseException




    def enter_vendor_name(self,name):
        self.log.info('Entering vendor name')
        vendor_name= self.find_element_by_name(Vendor_name_n)
        vendor_name.send_keys(name)
        self.log.info('Entered vendor name')


    def enter_vendor_id(self,name):
        self.log.info('Entering vendor id')
        vendor_name= self.find_element_by_name(Vendor_name_n)
        vendor_name.send_keys(name)
        self.log.info('Entered vendor id')


    def select_vendor_type(self):
        law=self.find_element_by_id(law_firm_type_id)
        service=self.find_element_by_id(service_provider_type_id)
        if law.is_selected():
            self.log.info('Law firm selected')
        elif service.is_selected():
            self.log.info('Service provider selected')
        else:
            law.click()
            self.log.info('Selecting law firm manually')

    def select_vendor_status(self):
        vendor_stat=self.find_element_by_id(vendor_status_active_id)
        self.log.info('Checking whether the status is selected')
        if vendor_stat.is_selected():
            self.log.info('vendor status is selected as active')
            return True

        else:
            self.log.info('Selecting vendor status as active')
            vendor_stat.click()
            self.log.info('Vendor selected as active')



    def add_vendor_details(self,tc_data):
        flag=False
        try:
            if self.verify_login():
                self.hover_on_side_bar(side_bar_xapth)
                self.take_screenshot(modulename)
                time.sleep(3)
                self.click_on_vendors()
                self.take_screenshot(modulename)
                # self.verify_page('Vendors'):
                self.take_screenshot(modulename)
                time.sleep(3)
                self.click_on_add_vendor()
                self.take_screenshot(modulename)
                # if self.verify_page_Add_vendor():
                self.take_screenshot(modulename)
                time.sleep(3)
                self.enter_vendor_name(tc_data['name'])
                time.sleep(3)
                self.enter_vendor_id(tc_data['id'])
                time.sleep(2)
                flag=True

                    # else:
                    #     self.log.info('failed to add vendor name and id')
                    #     self.take_screenshot(modulename)

                # else:
                #     self.log.info('failed to verify title vendors')
                #     self.take_screenshot(modulename)

            else:
                self.log.info('Failed to verify the page')
                self.take_screenshot(modulename)


        except BaseException:
            print('No such element exception')

        return flag



