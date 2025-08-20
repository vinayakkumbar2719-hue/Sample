import os
from datetime import datetime

from selenium.webdriver import ActionChains
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as Ec
class Base:
    def __init__(self, driver):
        self.driver = driver


    def take_screenshot(self, modulename, name_prefix="screenshot"):
        # Build folder path
        folder_path = os.path.join("..", "Screenshots", modulename)

        # Create folder if it doesn't exist
        os.makedirs(folder_path, exist_ok=True)

        # Generate timestamped filename
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        filename = f"{name_prefix}_{timestamp}.png"

        # Full file path
        filepath = os.path.join(folder_path, filename)

        # Save the screenshot
        self.driver.save_screenshot(filepath)

        return filepath

    def verify_page(self,pagename):
        # title=self.driver.title
        # if pagename in title:
        #     print('title verified successfully')
        # else:
        #     print('Pagename and title does not match')
        WebDriverWait(self.driver, 10).until(Ec.title_contains(pagename))


    # Customized waits

    def wait_till_element_is_visible(self,locator_type,locator_value):
        wait=WebDriverWait(self.driver,10)
        try:
            wait.until(Ec.visibility_of_element_located(locator_type,locator_value))
        except TimeoutError:
            raise TimeoutError('No element found')

    def wait_till_element_is_located(self,locator_type,locator_value):
        wait=WebDriverWait(self.driver,10)
        try:
            wait.until(Ec.presence_of_element_located(locator_type,locator_value))
        except TimeoutError:
            raise TimeoutError('No element found')


    def wait_till_element_is_clickable(self,locator_type,locator_value):
        wait=WebDriverWait(self.driver,10)
        try:
            element=wait.until(Ec.element_to_be_clickable(locator_type,locator_value))
            return element
        except TimeoutError:
            raise TimeoutError('No element found')


    def wait_till_text_is_present_in_ele(self,locator_type,locator_value,text):
        wait=WebDriverWait(self.driver,10)
        try:
            wait.until(Ec.text_to_be_present_in_element(locator_type,locator_value),text)
        except TimeoutError:
            raise TimeoutError('No element found')

    def wait_till_text_is_present_in_ele_value(self,locator_type,locator_value,text):
        wait=WebDriverWait(self.driver,10)
        try:
            wait.until(Ec.text_to_be_present_in_element_value(locator_type,locator_value),text)
        except TimeoutError:
            raise TimeoutError('No element found')

    def wait_till_the_frame_is_present_and_switch(self,locator_type,locator_value,text):
        wait=WebDriverWait(self.driver,10)
        try:
            wait.until(Ec.frame_to_be_available_and_switch_to_it(locator_type,locator_value),text)
        except TimeoutError:
            raise TimeoutError('No element found')



# Custom locator functions

    def find_element_by_id(self,id):
        return self.driver.find_element('id',id)

    def find_element_by_name(self,name):
        return self.driver.find_element('name',name)

    def find_element_by_class(self,class_name):
        return self.driver.find_element('class name',class_name)

    def find_element_by_tag(self,tag_name):
        return self.driver.find_element('tag name',tag_name)

    def find_element_by_css_selector(self,css_selector):
        return self.driver.find_element('css selector',css_selector)

    def find_element_by_link(self,link):
        return self.driver.find_element('link text',link)

    def find_element_by_partial_link(self,partial_link):
        return self.driver.find_element('partial link text',partial_link)

    def find_element_by_xpath(self,xpath):
        return self.driver.find_element('xpath',xpath)


#     verification

    def verify_title(self):
        return self.driver.title





#     side bar hover

    def hover_on_side_bar(self,side_bar_xapth):
        actions = ActionChains(self.driver)
        element=self.find_element_by_xpath(side_bar_xapth)
        actions.move_to_element(element).perform()



