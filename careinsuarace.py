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

try:
    wait = WebDriverWait(driver, 5)  # wait up to 20 sec
    health_fit = wait.until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "Health Fit"))
    )
    health_fit.click()
    print("✅ Clicked on 'Health Fit'")
except TimeoutException:
    print("❌ Could not find 'Health Fit' within 20 sec")
except Exception as e:
    print(f"❌ Error clicking 'Health Fit': {e}")

# submit

try:
    submit_btn = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "Submit"))
    )
    submit_btn.click()
    print("✅ Clicked on 'Submit'")
except Exception as e:
    print(f"❌ Could not click 'Submit': {e}")


# individual
try:
    individual_btn = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "Individual"))
    )
    individual_btn.click()
    print("✅ Clicked on '	Individual'")
except Exception as e:
    print(f"❌ Could not click 'Individual': {e}")


# click on total members

try:
    members_dropdown = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "Total Members\n2"))
    )
    members_dropdown.click()
    print("✅ Clicked on 'Total Members 2' dropdown")
except Exception as e:
    print(f"❌ Could not click on Total Members 2: {e}")


 # select 1

try:
    one_btn = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "1"))
    )
    one_btn.click()
    print("✅ Clicked on '1'")
except Exception as e:
    print(f"❌ Could not click '1': {e}")


# member1 select age

try:
    membersage_dropdown = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "Member 1\nSelect Age"))
    )
    membersage_dropdown.click()
    print("✅ Clicked on 'membersage_dropdown' dropdown")
except Exception as e:
    print(f"❌ Could not click on membersage_dropdown: {e}")


# age28

try:
    age_btn = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "28"))
    )
    age_btn.click()
    print("✅ Clicked on '28'")
except Exception as e:
    print(f"❌ Could not click '28': {e}")


# next_button

try:
    next_button = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "Next"))
    )
    next_button.click()
    print("✅ Clicked on 'next_button'")
except Exception as e:
    print(f"❌ Could not click 'next_button': {e}")


# history_next

try:
    history_next = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "Next"))
    )
    history_next.click()
    print("✅ Clicked on 'history_next'")
except Exception as e:
    print(f"❌ Could not click 'history_next': {e}")


# pincode

pin_field = wait.until(
    EC.element_to_be_clickable(
        (AppiumBy.ANDROID_UIAUTOMATOR,
         'new UiSelector().className("android.widget.EditText")')
    )
)
pin_field.click()
# email_field.clear()    # optional
pin_field.send_keys("400002")

# pincode_next

try:
    pincode_next = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "Next"))
    )
    pincode_next.click()
    print("✅ Clicked on 'pincode_next'")
except Exception as e:
    print(f"❌ Could not click 'pincode_next': {e}")


# buy_now

try:
    buy_now = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "BUY NOW"))
    )
    buy_now.click()
    print("✅ Clicked on 'buy_now'")
except Exception as e:
    print(f"❌ Could not click 'buy_now': {e}")

# mr

try:
    mr_btn = WebDriverWait(driver, 15 ).until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "MR"))
    )
    mr_btn.click()
    print("✅ Clicked on 'pincode_next'")
except Exception as e:
    print(f"❌ Could not click 'pincode_next': {e}")

# dob

dob_input = wait.until(
    EC.element_to_be_clickable((AppiumBy.XPATH, "(//android.widget.EditText)[4]"))
)
dob_input.click()
dob_input.send_keys("09021997")

# height

ht_input = wait.until(
    EC.element_to_be_clickable((AppiumBy.XPATH, '(//android.widget.EditText)[5]'))
)
ht_input.click()
ht_input.send_keys("175")

# weight

wt_input = wait.until(
    EC.element_to_be_clickable((AppiumBy.XPATH, '(//android.widget.EditText)[6]'))
)
wt_input.click()
wt_input.send_keys("65")


driver.execute_script(
    "mobile: scrollGesture",
    {
        "left": 100, "top": 500, "width": 300, "height": 800,
        "direction": "down",
        "percent": 0.7
    }
)


# mail id


email_field = wait.until(
    EC.element_to_be_clickable(
        (AppiumBy.ANDROID_UIAUTOMATOR,
         'new UiSelector().className("android.widget.EditText").instance(6)')
    )
)
email_field.click()
# email_field.clear()    # optional
email_field.send_keys("dokhalesaurabh@gmail.com")


# next_button

try:
    next_button = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "Next"))
    )
    next_button.click()
    print("✅ Clicked on 'next_button'")
except Exception as e:
    print(f"❌ Could not click 'next_button': {e}")

# Proposer details
# address line 1

edit_box = WebDriverWait(driver, 5).until(
    EC.presence_of_element_located((
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().className("android.widget.EditText").instance(0)'
    ))
)

edit_box.click()              # put the focus inside
# edit_box.clear()              # optional – remove old text
edit_box.send_keys("test auto")


# wait for the 3rd EditText inside the Permanent Address block
edit_box1 = WebDriverWait(driver, 5).until(
    EC.presence_of_element_located((
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().className("android.widget.EditText").instance(2)'
    ))
)

edit_box1.click()              # put the focus inside
# edit_box.clear()              # optional – remove old text
edit_box1.send_keys("test auto")


# same as permanent address
# wait until the checkbox is present & clickable
same_as_perm = WebDriverWait(driver, 20).until(
    EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "Same as Permanent Address"))
)

same_as_perm.click()


# next button

try:
    next_button = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "Next"))
    )
    next_button.click()
    print("✅ Clicked on 'next_button'")
except Exception as e:
    print(f"❌ Could not click 'next_button': {e}")


# Pan card


# Wait until the first EditText is visible

pan_field = wait.until(
    EC.element_to_be_clickable(
        (AppiumBy.ANDROID_UIAUTOMATOR,
         'new UiSelector().className("android.widget.EditText").instance(0)')
    )
)
pan_field.click()
# email_field.clear()    # optional
pan_field.send_keys("FYBPD8726G")



# Bank Account Number

bank_field = wait.until(
    EC.element_to_be_clickable(
        (AppiumBy.ANDROID_UIAUTOMATOR,
         'new UiSelector().className("android.widget.EditText").instance(1)')
    )
)
bank_field.click()
# email_field.clear()    # optional
bank_field.send_keys("95621856200")


# IFSC CODE

ifsc_field = wait.until(
    EC.element_to_be_clickable(
        (AppiumBy.ANDROID_UIAUTOMATOR,
         'new UiSelector().className("android.widget.EditText").instance(2)')
    )
)
ifsc_field.click()
# email_field.clear()    # optional
ifsc_field.send_keys("ibkl6562014")


# next

try:
    next_button = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "Next"))
    )
    next_button.click()
    print("✅ Clicked on 'next_button'")
except Exception as e:
    print(f"❌ Could not click 'next_button': {e}")



# Nominee

# mr

try:
    mr_btn = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "MR"))
    )
    mr_btn.click()
    print("✅ Clicked on 'MR'")
except Exception as e:
    print(f"❌ Could not click 'MR': {e}")


# First Name


f_name = wait.until(
    EC.element_to_be_clickable(
        (AppiumBy.ANDROID_UIAUTOMATOR,
         'new UiSelector().className("android.widget.EditText").instance(0)')
    )
)
f_name.click()
# email_field.clear()    # optional
f_name.send_keys("test")


# last name

l_name = wait.until(
    EC.element_to_be_clickable(
        (AppiumBy.ANDROID_UIAUTOMATOR,
         'new UiSelector().className("android.widget.EditText").instance(1)')
    )
)
l_name.click()
# email_field.clear()    # optional
l_name.send_keys("auto")



# Relation drop down

try:
    relation_dropdown = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "SON"))
    )
    relation_dropdown.click()
    print("✅ Clicked on 'relation' dropdown")
except Exception as e:
    print(f"❌ Could not click on relation_dropdown: {e}")


# relation select

try:
    reselect_btn = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "FATHER"))
    )
    reselect_btn.click()
    print("✅ Clicked on 'FATHER'")
except Exception as e:
    print(f"❌ Could not click 'FATHER': {e}")


# ndob

# dob

dob_input1 = wait.until(
    EC.element_to_be_clickable((AppiumBy.XPATH, "(//android.widget.EditText)[3]"))
)
dob_input1.click()
dob_input1.send_keys("02061971")


# nxt

try:
    next_button = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "Next"))
    )
    next_button.click()
    print("✅ Clicked on 'next_button'")
except Exception as e:
    print(f"❌ Could not click 'next_button': {e}")


# KYC VERIFICATION


upload_front = wait.until(
    EC.element_to_be_clickable(
        (AppiumBy.ANDROID_UIAUTOMATOR,
         'new UiSelector().description("Upload front").instance(0)')
    )
)

upload_front.click()    # <-- only click


# Gallery click

gallery_click = wait.until(
    EC.element_to_be_clickable(
        (AppiumBy.ANDROID_UIAUTOMATOR,
         'new UiSelector().className("android.widget.ImageView").instance(1)')
    )
)

gallery_click.click()    # <-- only click


# upload

upload_click = wait.until(
    EC.element_to_be_clickable(
        (AppiumBy.ANDROID_UIAUTOMATOR,
         'new UiSelector().className("android.view.View").instance(22)')
    )
)

upload_click.click()    # <-- only click


# back

upload_back = wait.until(
    EC.element_to_be_clickable(
        (AppiumBy.ANDROID_UIAUTOMATOR,
         'new UiSelector().description("Upload back").instance(0)')
    )
)

upload_back.click()    # <-- only click


# Gallery click

gallery_click = wait.until(
    EC.element_to_be_clickable(
        (AppiumBy.ANDROID_UIAUTOMATOR,
         'new UiSelector().className("android.widget.ImageView").instance(1)')
    )
)

gallery_click.click()    # <-- only click


upload_click = wait.until(
    EC.element_to_be_clickable(
        (AppiumBy.ANDROID_UIAUTOMATOR,
         'new UiSelector().className("android.view.View").instance(18)')
    )
)

upload_click.click()    # <-- only click



# proof document

address_click = wait.until(
    EC.element_to_be_clickable(
        (AppiumBy.ANDROID_UIAUTOMATOR,
         'new UiSelector().description("Aadhar").instance(1)')
    )
)

address_click.click()    # <-- only click

# voter

# Locate the element by its accessibility id
voter_id_btn = wait.until(
    EC.element_to_be_clickable(("accessibility id", "Voter ID"))
)

# Click the element
voter_id_btn.click()


upload_front = wait.until(
    EC.element_to_be_clickable(
        (AppiumBy.ANDROID_UIAUTOMATOR,
         'new UiSelector().description("Upload front")')
    )
)

upload_front.click()    # <-- only click


# Gallery click

gallery_click = wait.until(
    EC.element_to_be_clickable(
        (AppiumBy.ANDROID_UIAUTOMATOR,
         'new UiSelector().className("android.widget.ImageView").instance(1)')
    )
)

gallery_click.click()    # <-- only click


# upload

upload_click3 = wait.until(
    EC.element_to_be_clickable(
        (AppiumBy.ANDROID_UIAUTOMATOR,
         'new UiSelector().className("android.view.View").instance(26)')
    )
)

upload_click3.click()    # <-- only click


upload_back = wait.until(
    EC.element_to_be_clickable(
        (AppiumBy.ANDROID_UIAUTOMATOR,
         'new UiSelector().description("Upload back")')
    )
)

upload_back.click()    # <-- only click


# Gallery click

gallery_click = wait.until(
    EC.element_to_be_clickable(
        (AppiumBy.ANDROID_UIAUTOMATOR,
         'new UiSelector().className("android.widget.ImageView").instance(1)')
    )
)

gallery_click.click()    # <-- only click


upload_click = wait.until(
    EC.element_to_be_clickable(
        (AppiumBy.ANDROID_UIAUTOMATOR,
         'new UiSelector().className("android.view.View").instance(22)')
    )
)

upload_click.click()    # <-- only click


# next

try:
    next_button = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "Next"))
    )
    next_button.click()
    print("✅ Clicked on 'next_button'")
except Exception as e:
    print(f"❌ Could not click 'next_button': {e}")



# CARD DETAILS

card_click = wait.until(
    EC.element_to_be_clickable(
        (AppiumBy.ANDROID_UIAUTOMATOR,
         'new UiSelector().className("android.view.View").instance(24)')
    )
)

card_click.click()


# CARD NUMBER

card_number = wait.until(
    EC.element_to_be_clickable(
        (AppiumBy.ANDROID_UIAUTOMATOR,
         'new UiSelector().resourceId("cardNumber")')
    )
)
card_number.click()
# email_field.clear()    # optional
card_number.send_keys("5123456789012346")

# expiry date

exp_date = wait.until(
    EC.element_to_be_clickable(
        (AppiumBy.ANDROID_UIAUTOMATOR,
         'new UiSelector().resourceId("cardExpiry")')
    )
)
exp_date.click()
# email_field.clear()    # optional
exp_date.send_keys("0527")


# CVV

cvv = wait.until(
    EC.element_to_be_clickable(
        (AppiumBy.ANDROID_UIAUTOMATOR,
         'new UiSelector().resourceId("cardCvv")')
    )
)
cvv.click()
# email_field.clear()    # optional
cvv.send_keys("123")


# Card name

card_name = wait.until(
    EC.element_to_be_clickable(
        (AppiumBy.ANDROID_UIAUTOMATOR,
         'new UiSelector().resourceId("cardOwnerName")')
    )
)
card_name.click()
# email_field.clear()    # optional
card_name.send_keys("Test")


# check box


check_box = wait.until(
    EC.element_to_be_clickable(
        (AppiumBy.ANDROID_UIAUTOMATOR,
         'new UiSelector().resourceId("userConsentCheckbox")')
    )
)
check_box.click()


# PROCEED

proceed = wait.until(
    EC.element_to_be_clickable(
        (AppiumBy.ANDROID_UIAUTOMATOR,
         'new UiSelector().text("PROCEED")')
    )
)
proceed.click()


# otp enter

otp_enter = wait.until(
    EC.element_to_be_clickable(
        (AppiumBy.ANDROID_UIAUTOMATOR,
         'new UiSelector().resourceId("password")')
    )
)
otp_enter.click()
# email_field.clear()    # optional
otp_enter.send_keys("123456")



# pay

pay = wait.until(
    EC.element_to_be_clickable(
        (AppiumBy.ANDROID_UIAUTOMATOR,
         'new UiSelector().resourceId("submitBtn")')
    )
)
pay.click()





# Keep the script running so the session stays alive
while True:
    pass
