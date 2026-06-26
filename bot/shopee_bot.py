from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time

# เชื่อมกับ Chrome ที่เปิดด้วย --remote-debugging-port=9222
options = Options()
options.debugger_address = "127.0.0.1:9222"

driver = webdriver.Chrome(options=options)

print("เชื่อมต่อ Chrome สำเร็จ")

driver.get("https://affiliate.shopee.co.th/offer/product_offer")

print("รอหน้าเว็บโหลด...")
time.sleep(5)

# ค้นหาทุก Element ที่มีข้อความ "เอาลิงก์"
elements = driver.find_elements(By.XPATH, "//*[contains(text(),'เอาลิงก์')]")

print(f"เจอ {len(elements)} รายการ")

if len(elements) == 0:
    print("ไม่พบปุ่ม 'เอาลิงก์'")
    print("URL :", driver.current_url)
    print("Title :", driver.title)
    print("\n====== HTML บางส่วน ======\n")
    print(driver.page_source[:3000])
else:
    for e in elements:
        try:
            print("เจอข้อความ :", e.text)
            driver.execute_script("arguments[0].scrollIntoView();", e)
            time.sleep(1)
            driver.execute_script("arguments[0].click();", e)
            print("กดปุ่มสำเร็จ")
            break
        except Exception as ex:
            print("Error :", ex)

input("\nกด Enter เพื่อปิด...")
driver.quit()