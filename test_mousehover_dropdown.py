from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://uncodemy.com/")
    page.locator('//span[@id="categoriesBtn"]').hover()
    page.wait_for_timeout(5000)
    FSD = page.locator("//a[text()='Full-Stack-Development']")
    DS = page.locator("//a[text()='Data Science']")
    #ST = page.locator("//a[text()='Software Testing']")
    CT = page.locator("//a[text()='Cloud Tools']")
    DM = page.locator("//a[text()='Digital Marketing']")
    JT = page.locator("//a[text()='Java Technology+']")
    NS = page.locator("//a[text()='Network & Security']")
    PL = page.locator("//a[text()='Programming Language']")
    CTT = page.locator("//a[text()='CAD Training']")
    GD =  page.locator("//a[text()='Graphic Designing']")

    list = [FSD,DS,CT,DM,JT,NS,PL,CTT,GD]

    for i in list:
        i.hover()


        page.wait_for_timeout(6000)

