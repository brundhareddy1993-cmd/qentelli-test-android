import os

import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
import configparser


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


def test_app_launches_to_main_screen(driver):
    config = configparser.ConfigParser()
    config.optionxform = str
    config.read("pytest.ini", encoding="utf-8")
    android_cfg = config["android"]

    assert driver.current_package == android_cfg.get("appium:appPackage")
    expected_activity = android_cfg.get("appium:appActivity").rsplit(".", 1)[-1]
    assert driver.current_activity.endswith(expected_activity)
