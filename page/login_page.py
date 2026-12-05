import pytest
from utilities.common_utils import TestPage
from utilities.decorator import platform_dependency  

class LoginPage():
    def __init__(self, driver):
        self.driver = driver 

    def login_button(self) -> str:
        ... # indicates that the decorator takes control and provides the necessary xpaths 
    @platform_dependency(
            android="//android.view.ViewGroup[@content-desc='Sign In']",
            ios="//XCUIElementTypeButton[@name='Sign In']"
            ) #when the decorator is applied, it will replace the method with the appropriate xpath based on the platform specified in the pytest command line option.

    def continueButton(self)  -> str:
        ... # indicates that the decorator takes control and provides the necessary xpaths  
    @platform_dependency(
            android="//android.widget.Button[@content-desc='Continue']",    
        ios="//XCUIElementTypeButton[@name='Continue']"
            ) #when the decorator is applied, it will replace the method with the appropriate xpath based on the platform specified in the pytest command line option.
    
    def email_button(self) -> str:
        ... # indicates that the decorator takes control and provides the necessary xpaths
    @platform_dependency(   
        android="//android.widget.Button[contains(@text,'With email')]",
            ios="//XCUIElementTypeButton[contains(@name,'With Email')]"
            ) #when the decorator is applied, it will replace the method with the appropriate xpath based on the platform specified in the pytest command line option.      

    def enter_email_field(self) -> str:
        ... # indicates that the decorator takes control and provides the necessary xpaths      
    @platform_dependency(
        android="//android.widget.EditText[@resource-id='email']",
            ios="//XCUIElementTypeTextField[@label='email']"
    )
    def password_field(self) -> str:
        ... # indicates that the decorator takes control and provides the necessary xpaths
    @platform_dependency(       
        android="//android.widget.EditText[@content-desc='Password']",
            ios="//XCUIElementTypeSecureTextField[@name='Password']"
            ) #when the decorator is applied, it will replace the method with the appropriate xpath based on the platform specified in the pytest command line option.
  
    def click_login_button(self):

        ele = TestPage(self.driver).wait_for_appium_element(self.login_button)
        ele.click()


    @pytest.mark.parametrize("email,password", [("brundhashola@gmail.com", "10g21A04@8cr")])
    def choose_login_with_email(self, email,password):
        ele = TestPage(self.driver).wait_for_appium_element(self.email_button)
        ele.click()
        ele = TestPage(self.driver).wait_for_appium_element(self.enter_email_field)
        ele.send_keys(email)
        ele = TestPage(self.driver).wait_for_appium_element(self.continueButton)
        ele.click() 
        ele= TestPage(self.driver).wait_for_appium_element(self.password_field)
        ele.send_keys(password)   