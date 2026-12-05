from utilities.common_utils import TestPage
from utilities.decorator import platform_dependency  

class LoginPage:
    def __init__(self, driver):
        self.driver = driver 

    def login_button(self):
        ... # indicates that the decorator takes control and provides the necessary xpaths 
        @platform_dependency(
            android="//android.view.ViewGroup[@content-desc='Sign In']",ios="//XCUIElementTypeButton[@name='Sign In']")

    def click_login_button(self):

        ele = TestPage(driver).wait_for_appium_element(self.login_button)
        ele.click()

        

    def choose_login_with_email(self):
