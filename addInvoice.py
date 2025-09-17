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
wait = WebDriverWait(driver, 5)
# driver.find_element(
#     AppiumBy.ANDROID_UIAUTOMATOR,
#     'new UiSelector().text("UPONLY Pro")' n
# ).click()
# print("✅ App launched successfully. Session is active.")
# print("Press Ctrl+C to stop the script when you're done.")
try:
    wait = WebDriverWait(driver, 5)

    # Scroll into view and wait until element is present
    uponly_btn = wait.until(
        EC.presence_of_element_located((
            AppiumBy.ANDROID_UIAUTOMATOR,
            'new UiScrollable(new UiSelector().scrollable(true))'
            '.scrollIntoView(new UiSelector().text("UPONLY Pro"))'
        ))
    )
    uponly_btn.click()
    print("✅ Clicked on 'UPONLY Pro'")
except Exception as e:
    print(f"❌ Could not click 'UPONLY Pro': {e}")


element = driver.find_element(
    by=AppiumBy.ANDROID_UIAUTOMATOR,
    value='new UiSelector().className("android.view.View").instance(10)'
)
element.click()

# Add Invoice

from appium.webdriver.common.appiumby import AppiumBy

add_invoice = driver.find_element(
    AppiumBy.ANDROID_UIAUTOMATOR,
    'new UiSelector().description("Add invoice")'
)
add_invoice.click()


due_click = driver.find_element(
    AppiumBy.ANDROID_UIAUTOMATOR,
    'new UiSelector().description("On Receipt")'
)

due_click.click()


date_select = driver.find_element(
    AppiumBy.ANDROID_UIAUTOMATOR,
    'new UiSelector().description("18, Thursday, September 18, 2025")'
)

date_select.click()

# ok

ok = driver.find_element(
    AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().description("OK")'
)

ok.click()

# Your Name

edit_text = driver.find_element(
    AppiumBy.ANDROID_UIAUTOMATOR,
    'new UiSelector().className("android.widget.EditText").instance(0)'
)

# tap inside the field
edit_text.click()

# type the text
edit_text.send_keys("automation invoice")


try:
    driver.hide_keyboard()
except Exception:
    # Ignore if keyboard was already hidden
    pass


# # Scroll
#
#
# driver.find_element(
#     AppiumBy.ANDROID_UIAUTOMATOR,
#     'new UiScrollable(new UiSelector().scrollable(true)).scrollIntoView('
#     'new UiSelector().description("Add invoice"))'
# )
#





# Client Name


client_text = WebDriverWait(driver, 10).until(
    lambda d: d.find_element(
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().className("android.widget.EditText").instance(5)'
    )
)
client_text.click()
client_text.send_keys("Client automation")

try:
    driver.hide_keyboard()
except Exception:
    # Ignore if keyboard was already hidden
    pass


# ADD ITEMS


add_items = driver.find_element(
    AppiumBy.ANDROID_UIAUTOMATOR,
    'new UiSelector().description("Add items")'
)
add_items.click()



# ITEMS

# item name

item_name = driver.find_element(
    AppiumBy.ANDROID_UIAUTOMATOR,
    'new UiSelector().className("android.widget.EditText").instance(0)'
)

item_name.click()          # give it focus
item_name.send_keys("bat") # type text

# quantity

quantity = driver.find_element(
    AppiumBy.ANDROID_UIAUTOMATOR,
    'new UiSelector().className("android.widget.EditText").instance(1)'
)

quantity.click()          # give it focus
quantity.send_keys("500") # type text


# rate

rate = driver.find_element(
    AppiumBy.ANDROID_UIAUTOMATOR,
    'new UiSelector().className("android.widget.EditText").instance(2)'
)

rate.click()          # give it focus
rate.send_keys("600") # type text



# gst

gst = driver.find_element(
    AppiumBy.ANDROID_UIAUTOMATOR,
    'new UiSelector().className("android.widget.EditText").instance(3)'
)

gst.click()          # give it focus
gst.send_keys("2") # type text


try:
    driver.hide_keyboard()
except Exception:
    # Ignore if keyboard was already hidden
    pass


# save

save_btn = driver.find_element(
    AppiumBy.ANDROID_UIAUTOMATOR,
    'new UiSelector().description("Save")'
)
save_btn.click()


try:
    driver.hide_keyboard()
except Exception:
    # Ignore if keyboard was already hidden
    pass












while True:
    pass
