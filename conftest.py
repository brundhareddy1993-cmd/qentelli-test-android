import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
import configparser
from utilities.common_utils import TestPage
from appium.options.ios import XCUITestOptions
from functools import wraps
import os

def pytest_addoption(parser):
    parser.addoption(
        "--platform",
        action="store",
        default="android",
        help="Specify the platform to run tests on (android or ios).",
    )

#now write a decorator so that we can get the xpaths based on the platform



@pytest.fixture(scope="Session", autouse=True)
@pytest.mark.parametrize("mail,password", [("brundhashola@gmail.com","10g21A04@8cr")])
@pytest.mark.regression
def driver():
    config = configparser.ConfigParser()
    config.optionxform = str
    config.read("pytest.ini", encoding="utf-8")

    android_cfg = config["android"]

    options = UiAutomator2Options()
    options.platform_name = android_cfg.get("platformName")
    options.automation_name = android_cfg.get("automationName")
    options.device_name = android_cfg.get("deviceName")
    options.udid = android_cfg.get("udid")
    options.app_package = android_cfg.get("appPackage")
    server_url = os.getenv("APPIUM_SERVER_URL", "http://127.0.0.1:4723")
    appium_driver = webdriver.Remote(server_url, options=options)
    try:
        yield appium_driver
    finally:
        appium_driver.quit()
    config = configparser.ConfigParser()
    config.optionxform = str
    config.read("pytest.ini", encoding="utf-8")
    android_cfg = config["android"]
    assert driver.current_package == android_cfg.get("appium:appPackage")
    # Locate the username and password fields
    # Using Accessibility ID (Recommended)


@pytest.fixture(scope="Session", autouse=True)
def driver():
    bundle_id = os.getenv("IOS_BUNDLE_ID")
    if not bundle_id:
        pytest.fail("Set IOS_BUNDLE_ID to the iOS app's bundle identifier.")

    device_name = os.getenv("IOS_DEVICE_NAME")
    if not device_name:
        pytest.fail("Set IOS_DEVICE_NAME to the iOS simulator or device name.")

    options = XCUITestOptions()
    options.platform_name = "iOS"
    options.automation_name = "XCUITest"
    options.device_name = device_name
    options.bundle_id = bundle_id

    udid = os.getenv("IOS_UDID")
    if udid:
        options.udid = udid

    platform_version = os.getenv("IOS_PLATFORM_VERSION")
    if platform_version:
        options.platform_version = platform_version

    app_path = os.getenv("IOS_APP_PATH")
    if app_path:
        options.app = app_path

    options.no_reset = os.getenv("IOS_NO_RESET", "false").lower() == "true"
    options.new_command_timeout = int(os.getenv("APPIUM_NEW_COMMAND_TIMEOUT", "60"))

    server_url = os.getenv("APPIUM_SERVER_URL", "http://127.0.0.1:4723")
    appium_driver = webdriver.Remote(server_url, options=options)
    try:
        yield appium_driver
    finally:
        appium_driver.quit()


