
import os
import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
import configparser
from appium.webdriver.extensions.android.nativekey import AndroidKey
from selenium.webdriver.common.actions import interaction
from selenium.webdriver.common.actions.action_builder import ActionBuilder
from selenium.webdriver.common.actions.pointer_input import PointerInput
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestPage:
    def __init__(self, driver):
        self.driver = driver
    
    def wait_for_appium_element(self, xpath, timeout=10):
        wait = WebDriverWait(self.driver, 15)

        # 1. Wait for and click "Sign In" on the initial onboarding screen
        ele = wait.until(EC.element_to_be_clickable(
        (AppiumBy.XPATH, xpath)
        ))
        return ele

    def send_keys_to_element(self, xpath, text, timeout=10):
        wait = WebDriverWait(self.driver, timeout)
        element = wait.until(EC.presence_of_element_located((AppiumBy.XPATH, xpath)))
        element.send_keys(text)

    def appium_click_dropdown_operation(self, dropdown_xpath,option_xpath, selected_option_id):
        # Click on the dropdown element
        dropdown_element = self.wait_for_appium_element(dropdown_xpath)
        dropdown_element.click()

        # Select an option from the dropdown
        option_to_select = self.wait_for_appium_element(option_xpath)
        option_to_select.click()

        # Verify that the selected option is displayed
        selected_option = self.wait_for_appium_element(selected_option_id)
        assert selected_option.text == "Option 1"
    """
    def scroll_to_element(self, xpath):
        # Scroll to an element with specific text
        element = driver.find_element("android=new UiScrollable(new UiSelector().scrollable(true)).scrollIntoView(new UiSelector().text(\"Target Element Text\"))")
        assert element is not None
    """
    def swipe_gesture(driver, start_x, start_y, end_x, end_y):
        # Perform a swipe gesture from one point to another
    
        finger = PointerInput(interaction.POINTER_TOUCH, "finger")
        actions = ActionBuilder(driver, mouse=finger)
        actions.pointer_action.move_to_location(start_x, start_y)
        actions.pointer_action.pointer_down()
        actions.pointer_action.pause(0.1)
        actions.pointer_action.move_to_location(end_x, end_y)
        actions.pointer_action.release()
        actions.perform()

    def long_press_gesture(driver):
        # Perform a long press gesture on an element
        element = driver.find_element("id", "com.example.app:id/long_press_element")

        finger = PointerInput(interaction.POINTER_TOUCH, "finger")
        actions = ActionBuilder(driver, mouse=finger)
        actions.pointer_action.move_to(element)
        actions.pointer_action.pointer_down()
        actions.pointer_action.pause(2)  # Long press for 2 seconds
        actions.pointer_action.release()
        actions.perform()

    def tap_by_coordinates(driver, x, y):
        # Perform a tap action at the specified coordinates
        finger = PointerInput(interaction.POINTER_TOUCH, "finger")
        actions = ActionBuilder(driver, mouse=finger)
        actions.pointer_action.move_to_location(x, y)
        actions.pointer_action.pointer_down()
        actions.pointer_action.pause(0.1)
        actions.pointer_action.release()
        actions.perform()