import allure

def add_screenshot(driver):
    allure.attach(driver.get_screenshot_as_png(), 'screenshot', allure.attachment_type.PNG)
