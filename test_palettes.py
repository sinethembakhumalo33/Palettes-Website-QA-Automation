from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

options = Options()
options.add_argument("--window-size=1440,1000")

driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 30)

print("\n========== TC006.11: DESKTOP CONTACT BUTTON TEST ==========")

try:
    driver.set_page_load_timeout(60)
    driver.get("https://www.palettes.co.za/")

    wait.until(EC.invisibility_of_element_located((By.ID, "splash-img")))

    time.sleep(2)

    contact_section = driver.find_element(
        By.CSS_SELECTOR, '[data-scroll-index="6"]'
    )

    driver.execute_script(
        "arguments[0].scrollIntoView({block: 'center'});",
        contact_section
    )

    time.sleep(3)

    button = driver.find_element(
        By.CSS_SELECTOR, "#contact_form button[type='submit']"
    )

    print("\nBUTTON TEXT:", button.text)
    print("VISIBLE:", button.is_displayed())
    print("ENABLED:", button.is_enabled())
    print("TYPE:", button.get_attribute("type"))

    passed = 0
    failed = 0

    if button.is_displayed():
        print("PASS - Submit button is visible")
        passed += 1
    else:
        print("FAIL - Submit button is not visible")
        failed += 1

    if button.is_enabled():
        print("PASS - Submit button is enabled")
        passed += 1
    else:
        print("FAIL - Submit button is disabled")
        failed += 1

    if button.text.strip() == "SEND MESSAGE":
        print("PASS - Correct button label")
        passed += 1
    else:
        print("CHECK - Unexpected button label")
        failed += 1

    print("\nNOTE: No message will be submitted.")

    print("\n========== SUMMARY ==========")
    print("Passed:", passed)
    print("Check required:", failed)

    driver.save_screenshot("tc006_desktop_contact_button.png")

    print("\nScreenshot saved.")

finally:
    driver.quit()
    print("\nBrowser closed.")

print("\n========== TEST COMPLETED ==========")