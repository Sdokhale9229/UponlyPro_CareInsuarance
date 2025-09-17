from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy  # Add this import
from selenium.webdriver.common.action_chains import ActionChains
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

# --- Desired Capabilities ---
opts = UiAutomator2Options()
opts.platform_name = "Android"
opts.automation_name = "UiAutomator2"
opts.device_name = "OnePlus KB2001"
opts.udid = "192.168.1.185:5555"   # or your USB device id
opts.app_package = "com.uponlytech.pro"
opts.app_activity = ".MainActivity"
opts.app_wait_activity = "*,*.MainActivity"
opts.no_reset = True
opts.full_reset = False
opts.disable_hidden_api_policy_command = True
opts.ignore_hidden_api_policy_error = True

# --- Start Appium session (just opens the app) ---
driver = webdriver.Remote("http://127.0.0.1:4723", options=opts)

print("✅ App launched successfully. Session is active.")
print("Press Ctrl+C to stop the script when you're done.")


# --- Wait for and click the element ---
xpath = ("//android.widget.FrameLayout[@resource-id='android:id/content']"
         "/android.widget.FrameLayout/android.view.View/android.view.View"
         "/android.view.View/android.view.View/android.view.View[2]"
         "/android.view.View/android.widget.ImageView/android.view.View[1]")

try:
    element = WebDriverWait(driver, 30).until(
        EC.element_to_be_clickable((AppiumBy.XPATH, xpath))
    )
    element.click()
    print("✅ Clicked the target element")
except Exception as e:
    print(f"❌ Could not click the target element: {e}")




# Keep the script running so the session stays alive
while True:
    pass
