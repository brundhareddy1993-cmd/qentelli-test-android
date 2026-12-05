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

@pytest.fixture(scope="Session", autouse=True)
def driver():
    config = configparser.ConfigParser()
    config.optionxform = str
    config.read("config.ini", encoding="utf-8")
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



@pytest.fixture(scope="Session", autouse=True)
def driver():
    config = configparser.ConfigParser()
    config.optionxform = str
    config.read("config.ini", encoding="utf-8")
    ios_cfg = config["IOS"]
    bundle_id = ios_cfg.get("IOS_BUNDLE_ID")
    device_name = ios_cfg.get("IOS_DEVICE_NAME")
    options = XCUITestOptions()
    options.platform_name = "iOS"
    options.automation_name = "XCUITest"
    options.device_name = device_name
    options.bundle_id = bundle_id
    udid = ios_cfg.get("IOS_UDID")
    if udid:
        options.udid = udid
    platform_version = ios_cfg.get("IOS_PLATFORM_VERSION")
    if platform_version:
        options.platform_version = platform_version
    app_path = ios_cfg.get("IOS_APP_PATH")
    if app_path:
        options.app = app_path
    options.no_reset = ios_cfg.get("IOS_NO_RESET", "false").lower() == "true"
    options.new_command_timeout = int(ios_cfg.get("IOS_NEW_COMMAND_TIMEOUT", "60"))
    server_url = os.getenv("APPIUM_SERVER_URL", "http://127.0.0.1:4723")
    appium_driver = webdriver.Remote(server_url, options=options)
    try:
        yield appium_driver
    finally:
        appium_driver.quit()


