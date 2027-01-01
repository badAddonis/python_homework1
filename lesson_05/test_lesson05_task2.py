from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


def test_form_submission():
    driver = webdriver.Chrome()
    driver.get("https://httpbin.qa-territory.online/forms/post")

    url_before = driver.current_url

    name_input = driver.find_element(By.NAME, "custname")
    name_input.send_keys("Ivan")

    submit_button = driver.find_element(
        By.XPATH, "//button[contains(., 'Submit')]"
    )
    submit_button.click()

    WebDriverWait(driver, 10).until(
        lambda d: d.current_url != url_before
    )

    assert driver.current_url != url_before

    driver.quit()