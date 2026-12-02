import os

import pytest
from appium import webdriver
from appium.options.ios import XCUITestOptions


@pytest.fixture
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


def test_ios_app_launches_to_foreground(driver):
    bundle_id = os.environ["IOS_BUNDLE_ID"]
    assert driver.query_app_state(bundle_id) == 4, (
        f"Expected {bundle_id} to be running in the foreground."
    )