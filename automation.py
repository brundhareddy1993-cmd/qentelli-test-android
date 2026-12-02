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



@pytest.fixture
def driver():
    config = configparser.ConfigParser()
    config.optionxform = str
    config.read("pytest.ini", encoding="utf-8")

    android_cfg = config["android"]
    device_udid = os.getenv("ANDROID_UDID","00093348H001219")
    if not device_udid:
        pytest.fail("Set ANDROID_UDID to the phone serial shown by `adb devices`.")

    options = UiAutomator2Options()
    options.platform_name = android_cfg.get("platformName")
    options.automation_name = android_cfg.get("automationName")
    options.device_name = android_cfg.get("deviceName")
    options.udid = "00093348H001219"
    options.app_package = android_cfg.get("appPackage")
    #options.app_activity = android_cfg.get("appActivity")
    #options.no_reset = android_cfg.getboolean("noReset", fallback=False)
    #options.new_command_timeout = android_cfg.getint("newCommandTimeout", fallback=60)

    server_url = os.getenv("APPIUM_SERVER_URL", "http://127.0.0.1:4723")
    appium_driver = webdriver.Remote(server_url, options=options)
    try:
        yield appium_driver
    finally:
        appium_driver.quit()


def wait_for_appium_element(driver, xpath, timeout=10):
    wait = WebDriverWait(driver, 15)

    # 1. Wait for and click "Sign In" on the initial onboarding screen
    ele = wait.until(EC.element_to_be_clickable(
    (AppiumBy.XPATH, xpath)
    ))
    return ele

def test_app_launches_to_main_screen(driver):
    config = configparser.ConfigParser()
    config.optionxform = str
    config.read("pytest.ini", encoding="utf-8")
    android_cfg = config["android"]

    assert driver.current_package == android_cfg.get("appium:appPackage")
    #expected_activity = android_cfg.get("appium:appActivity").rsplit(".", 1)[-1]
    #assert driver.current_activity.endswith(expected_activity)

def test_login(driver):
    # Locate the username and password fields
    # Using Accessibility ID (Recommended)
    ele = wait_for_appium_element(driver, "//android.view.ViewGroup[@content-desc='Sign In']")
    ele.click()
   

    # Alternative: Using XPath
    ele = wait_for_appium_element(driver, "//android.widget.Button[@text='With email We'll send a verification code to your email address.']")
    ele.click()
    ele  = wait_for_appium_element(driver, "//android.widget.EditText[@resource-id='email']")
    ele.send_keys("brundhasholaganga@gmail.com")
    ele = wait_for_appium_element(driver, "//android.widget.Button[@text='Continue']")
    ele.click()

    #password_field = driver.find_element(AppiumBy.XPATH, "//android.widget.EditText[@resource-id='password']")
    ele  =  wait_for_appium_element(driver, "//android.widget.EditText[@resource-id='password']")
    ele.send_keys("10g21A04@8cr")


    # Click the login button
    ele = wait_for_appium_element(driver, "//android.widget.Button[@text='Continue']")
    ele.click()



def test_appium_click_dropdown_operation(driver):
    # Click on the dropdown element
    dropdown_element = driver.find_element("id", "com.example.app:id/dropdown")
    dropdown_element.click()

    # Select an option from the dropdown
    option_to_select = driver.find_element("xpath", "//android.widget.TextView[@text='Option 1']")
    option_to_select.click()

    # Verify that the selected option is displayed
    selected_option = driver.find_element("id", "com.example.app:id/selected_option")
    assert selected_option.text == "Option 1"



def test_tap_by_coordinates(driver, x=540, y=1200):
    finger = PointerInput(interaction.POINTER_TOUCH, "finger")
    actions = ActionBuilder(driver, mouse=finger)
    actions.pointer_action.move_to_location(x, y)
    actions.pointer_action.pointer_down()
    actions.pointer_action.pause(0.1)
    actions.pointer_action.release()
    actions.perform()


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
    element = driver.find_element("android=new UiScrollable(new UiSelector().scrollable(true)).scrollIntoView(new UiSelector().text(\"Target Element Text\"))")
    assert element is not None

def test_swipe_gesture(driver):
    # Perform a swipe gesture from one point to another
    start_x = 500
    start_y = 1500
    end_x = 500
    end_y = 500

    finger = PointerInput(interaction.POINTER_TOUCH, "finger")
    actions = ActionBuilder(driver, mouse=finger)
    actions.pointer_action.move_to_location(start_x, start_y)
    actions.pointer_action.pointer_down()
    actions.pointer_action.pause(0.1)
    actions.pointer_action.move_to_location(end_x, end_y)
    actions.pointer_action.release()
    actions.perform()

def test_long_press_gesture(driver):
    # Perform a long press gesture on an element
    element = driver.find_element("id", "com.example.app:id/long_press_element")

    finger = PointerInput(interaction.POINTER_TOUCH, "finger")
    actions = ActionBuilder(driver, mouse=finger)
    actions.pointer_action.move_to(element)
    actions.pointer_action.pointer_down()
    actions.pointer_action.pause(2)  # Long press for 2 seconds
    actions.pointer_action.release()
    actions.perform()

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

