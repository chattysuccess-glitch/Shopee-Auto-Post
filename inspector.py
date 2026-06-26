from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    browser = p.chromium.launch(
        channel="chrome",
        headless=False
    )

    page = browser.new_page()

    page.goto("https://affiliate.shopee.co.th/offer/product_offer")

    print("ล็อกอินให้เรียบร้อย แล้วกด Resume ใน Inspector")

    page.pause()

    browser.close()