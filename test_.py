from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.locator("//input[@name='username']").fill('Admin')
    page.locator("//input[@type='password']").fill("admin123")
    page.locator("//*[@type='submit']").click()
    page.go_back()
    page.wait_for_timeout(1000)
    page.go_forward()
    page.wait_for_timeout(1000)
    page.reload()
    page.wait_for_timeout(5000)
    title = page.title()
    print(title)


# with sync_playwright() as p:
#     browser = p.chromium.launch(headless=False)
#     page = browser.new_page()
#     page.goto("https://demo.automationtesting.in/Register.html")
#     page.locator("//*[@placeholder='First Name']").fill("Harshdip")
#     page.locator("//*[@placeholder='Last Name']").fill("Badgujar")
#     page.locator("//*[@ng-model='Adress']").fill("Pune")
#     page.locator("//*[@type='email']").fill("harshdip@gmail.com")
#     page.locator("//*[@type='tel']").fill("7420817272")
#     page.locator("//*[@value='Male']").click()
#     page.locator("//*[@id='checkbox3']").click()
#     page.locator("//*[@id='checkbox2']").click()
#
#     #select tag dropdown
#
#     skills = page.locator("//select[@id='Skills']")
#     skills.select_option("C")
#
#     day = page.locator("//select[@placeholder='Day']")
#     day.select_option("10")
#
#     month = page.locator("//select[@placeholder='Month']")
#     month.select_option("August")
#
#     year = page.locator("//select[@placeholder='Year']")
#     year.select_option('2001')
#
#     # Multiselect dropdown
#
#     page.locator('//*[@id="msdd"]').click()
#     arabic = page.locator('//*[text() = "Arabic"]')
#     catalan = page.locator('//*[text() = "Catalan"]')
#     english = page.locator('//*[text() = "English"]')
#     dutch = page.locator('//*[text() = "Dutch"]')
#
#     lang = [arabic,catalan,english,dutch]
#     for i in lang:
#         i.click()
#
#     page.locator('//*[text() = "Skills"]').click()
#
#
#     page.locator('//*[@role="combobox"]').click()
#     page.locator('//*[@type="search"]').fill('India')
#     page.locator('//*[@type="search"]').press('Enter')
#
#     page.wait_for_timeout(5000)





    





# with sync_playwright() as p:
#     browser = p.chromium.launch(headless=False)
#     page = browser.new_page()
#     page.goto("https://www.demoblaze.com/")
#     page.locator("//*[@id='login2']").click()
#     page.locator("//*[@id='loginusername']").fill("hp13469@gmail.com")
#     page.locator("//*[@id='loginpassword']").fill("Harsh")
#     page.locator("//*[@onclick='logIn()']").click()
#     page.wait_for_timeout(5000)
#     page.locator("//*[text()='Samsung galaxy s6']").click()
#     page.locator("//*[@onclick='addToCart(1)']").click()
#     page.wait_for_timeout(8000)



