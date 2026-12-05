import os
import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
import configparser
from appium.webdriver.extensions.android.nativekey import AndroidKey
from selenium.webdriver.common.actions import interaction
from selenium.webdriver.common.actions.action_builder import ActionBuilder
from selenium.webdriver.common.actions.pointer_input import PointerInput
from selenium.webdriver.support import expected_conditions as EC
from utilities.common_utils import *
from appium.options.ios import XCUITestOptions
from page.login_page import LoginPage


def test_click_login_button(driver):
    try:
        login_page = LoginPage(driver)
        login_page.click_login_button()

    except Exception as e:
        assert False, f"Test failed due to an exception: {e}"

def test_choose_login_with_email(driver):
    try:
        login_page = LoginPage(driver)
        login_page.choose_login_with_email()

    except Exception as e:
        assert False, f"Test failed due to an exception: {e}"


def test_tap_by_coordinates(driver, x=540, y=1200):
    #tap_by_coordinates(driver, x, y)
    """
    
    """
def test_keyboard_and_keycode_operations(driver):

    # 1. Check if soft keyboard is open and hide it
    if driver.is_keyboard_shown():
        driver.hide_keyboard()

    # 2. Send hardware / system keys (Enter, Back, Home, Volume, Delete)
    driver.press_keycode(AndroidKey.ENTER)
    driver.press_keycode(AndroidKey.BACK)
    driver.press_keycode(AndroidKey.DEL)

    # 3. Trigger IME Search/Done action on the keyboard
    driver.execute_script("mobile: performEditorAction", {"action": "search"})

def test_scroll_to_element(driver):
    # Scroll to an element with specific text
    #scroll_to_element(driver)
    """
    
    """

def test_swipe_gesture(driver, start_x=500, start_y=1500, end_x=500, end_y=500):
    # Perform a swipe gesture from one point to another
  
    #swipe_gesture(driver, start_x, start_y, end_x, end_y)
    """
    """

def test_long_press_gesture(driver):
    # Perform a long press gesture on an element
    #long_press_gesture(driver)
    """
    """

def test_camera_interaction(driver):
    # Open the camera app and take a picture
    driver.start_activity("com.android.camera", "com.android.camera.Camera")
    capture_button = driver.find_element("id", "com.android.camera:id/shutter_button")
    capture_button.click()
    # Add assertions to verify that the picture was taken successfully

def test_calculator_operations(driver):
    # Open the calculator app and perform a calculation
    driver.start_activity("com.android.calculator2", "com.android.calculator2.Calculator")
    driver.find_element("id", "com.android.calculator2:id/digit_5").click()
    driver.find_element("id", "com.android.calculator2:id/op_add").click()
    driver.find_element("id", "com.android.calculator2:id/digit_3").click()
    driver.find_element("id", "com.android.calculator2:id/eq").click()
    result = driver.find_element("id", "com.android.calculator2:id/result").text
    assert result == "8"

