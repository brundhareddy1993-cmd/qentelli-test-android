# Qentelli Android Automation Tests

This repository contains a Python and Appium test framework for automating an Android application. It uses pytest for test discovery and Appium's UiAutomator2 driver for interacting with the application.

The project includes reusable page objects, wait helpers, and example tests for login, keyboard operations, gestures, camera, calculator, and other Android interactions.

## Technology Stack

- Python 3
- pytest
- Appium Python Client
- Appium Server
- UiAutomator2
- Selenium WebDriver wait utilities

## Prerequisites

Install and configure the following before running the tests:

- Python 3.10 or later
- Android SDK and platform tools
- An Android emulator or a physical Android device
- Appium Server
- UiAutomator2 Appium driver
- Java JDK
- USB debugging enabled for a physical device

Verify that the required tools are available:

```powershell
python --version
adb devices
appium --version
appium driver list --installed
```

If the UiAutomator2 driver is not installed:

```powershell
appium driver install uiautomator2
```

## Installation

Clone the repository and create a virtual environment:

```powershell
git clone https://github.com/brundhareddy1993-cmd/qentelli-test-android.git
cd qentelli-test-android
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Android Configuration

Update `config.ini` with the details of the Android device and application under test:

```ini
[android]
platformName = Android
automationName = UiAutomator2
udid = YOUR_DEVICE_UDID
deviceName = YOUR_DEVICE_NAME
appPackage = YOUR_APP_PACKAGE
appActivity = YOUR_APP_ACTIVITY
noReset = False
newCommandTimeout = 60
```

To find the device UDID:

```powershell
adb devices
```

If the application under test is a local APK, add it to the Appium options or configure Appium to install the application on the device.

## Start Appium

Start the Appium server in a separate terminal:

```powershell
appium --address 127.0.0.1 --port 4723
```

The default server URL is `http://127.0.0.1:4723`. It can be overridden with the `APPIUM_SERVER_URL` environment variable:

```powershell
$env:APPIUM_SERVER_URL = "http://127.0.0.1:4723"
```

## Running Tests

Run the complete test module:

```powershell
pytest tests/test_automation.py -v
```

Run a specific test:

```powershell
pytest tests/test_automation.py::test_click_login_button -v
```

Collect tests without executing them:

```powershell
pytest --collect-only -q
```

## iOS Support

The repository contains initial XCUITest configuration and environment-variable support in `conftest.py`. Configure iOS tests with:

```powershell
$env:IOS_BUNDLE_ID = "com.example.app"
$env:IOS_DEVICE_NAME = "iPhone 16"
$env:IOS_UDID = "YOUR_IOS_UDID"
$env:IOS_PLATFORM_VERSION = "18.0"
$env:IOS_APP_PATH = "C:\path\to\application.app"
$env:IOS_NO_RESET = "false"
```

An iOS simulator or device must have Xcode, WebDriverAgent, and Appium's XCUITest driver configured. Install the driver with:

```powershell
appium driver install xcuitest
```

## Project Structure

```text
.
|-- conftest.py             # pytest fixtures and Appium server setup
|-- config.ini              # Android and iOS configuration values
|-- pytest.ini              # pytest discovery configuration
|-- requirements.txt        # Python dependencies
|-- page/
|   `-- login_page.py       # Login page object and locators
|-- tests/
|   `-- test_automation.py  # Example automation tests
`-- utilities/
    |-- common_utils.py     # Wait and gesture helpers
    `-- decorator.py        # Android/iOS locator decorator
```

## pytest Configuration

`pytest.ini` discovers Python files with these patterns:

- `automation.py`
- `test_*.py`
- `*_test.py`

## Troubleshooting

### Device not found

Check the adb connection:

```powershell
adb devices
adb kill-server
adb start-server
```

Ensure the UDID in `config.ini` matches the identifier shown by `adb devices`.

### Cannot connect to Appium

- Confirm Appium is running on port `4723`.
- Confirm `APPIUM_SERVER_URL` points to the correct server.
- If using a remote Appium server, replace the host and port in `APPIUM_SERVER_URL`.

### Application does not start

- Verify `appPackage` and `appActivity`.
- Confirm that the application is installed:

```powershell
adb shell pm list packages | findstr YOUR_APP_PACKAGE
```

### Session has no package or wrong application

Set the correct package and activity in `config.ini`, then restart the Appium server and test session.
