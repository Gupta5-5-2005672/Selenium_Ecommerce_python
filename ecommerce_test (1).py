from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Browser setup
driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 10)

print("Browser khul gaya!")

try:
    # ── 1. Website open karo ─────────────────────────────
    driver.get("https://www.saucedemo.com")
    print("✅ Website open hui")
    time.sleep(1)

    # ── 2. Login karo ────────────────────────────────────
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    print("✅ Login ho gaya")
    time.sleep(1)

    # ── 3. Products page check karo ──────────────────────
    title = driver.find_element(By.CLASS_NAME, "title").text
    print(f"✅ Page title: {title}")
    time.sleep(1)

    # ── 4. Pehla product cart mein daalo ─────────────────
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    print("✅ Product cart mein add hua")
    time.sleep(1)

    # ── 5. Cart mein jao ─────────────────────────────────
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    print("✅ Cart khuli")
    time.sleep(1)

    # ── 6. Checkout karo ─────────────────────────────────
    driver.find_element(By.ID, "checkout").click()
    driver.find_element(By.ID, "first-name").send_keys("Rahul")
    driver.find_element(By.ID, "last-name").send_keys("Sharma")
    driver.find_element(By.ID, "postal-code").send_keys("110001")
    driver.find_element(By.ID, "continue").click()
    print("✅ Checkout form fill hua")
    time.sleep(1)

    # ── 7. Order finish karo ─────────────────────────────
    driver.find_element(By.ID, "finish").click()
    msg = driver.find_element(By.CLASS_NAME, "complete-header").text
    print(f"✅ Order complete! Message: {msg}")
    time.sleep(2)

    print("\n🎉 SAARE TESTS PASS HO GAYE!")

except Exception as e:
    print(f"\n❌ Error aaya: {e}")

finally:
    driver.quit()
    print("Browser band ho gaya.")
