import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@allure.feature("UI Tests")
class TestUI:

    @allure.title("Регистрация студента на DemoQA")
    def test_registration_form(self, driver):
        with allure.step("Открыть страницу регистрации"):
            driver.get("https://demoqa.com/automation-practice-form")
            driver.execute_script("document.querySelector('footer')?.remove()")
            driver.execute_script("document.getElementById('fixedban')?.remove()")

        with allure.step("Заполнить имя и фамилию"):
            driver.find_element(By.ID, "firstName").send_keys("Alex")
            driver.find_element(By.ID, "lastName").send_keys("Egorov")

        with allure.step("Заполнить email"):
            driver.find_element(By.ID, "userEmail").send_keys("alex@egorov.com")

        with allure.step("Выбрать пол"):
            driver.find_element(By.XPATH, "//label[text()='Male']").click()

        with allure.step("Заполнить телефон"):
            driver.find_element(By.ID, "userNumber").send_keys("1234567890")

        with allure.step("Заполнить адрес"):
            driver.execute_script("arguments[0].scrollIntoView(true);",
                driver.find_element(By.ID, "currentAddress"))
            driver.find_element(By.ID, "currentAddress").send_keys("Some street 1")

        with allure.step("Выбрать штат"):
            driver.find_element(By.ID, "state").click()
            WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, "//div[text()='NCR']"))
            ).click()

        with allure.step("Выбрать город"):
            driver.find_element(By.ID, "city").click()
            WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, "//div[text()='Delhi']"))
            ).click()

        with allure.step("Отправить форму"):
            driver.execute_script("arguments[0].scrollIntoView(true);",
                driver.find_element(By.ID, "submit"))
            driver.find_element(By.ID, "submit").click()

        with allure.step("Проверить результат"):
            WebDriverWait(driver, 10).until(
                EC.visibility_of_element_located((By.ID, "example-modal-sizes-title-lg"))
            )
            assert "Thanks for submitting the form" in driver.page_source
