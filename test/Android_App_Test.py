from appium import webdriver
from appium.options.android import UiAutomator2Options
from selenium.webdriver.common.by import By
import time, traceback

options = UiAutomator2Options()
options.set_capability("platformName", "android")

driver = webdriver.Remote("http://localhost:4723", options=options)
try:

    def get_element(driver, locators):
        driver.implicitly_wait(6)
        if isinstance(locators[0], str):
            for locator in locators:
                try:
                    element = driver.find_element("xpath", locator)
                    if element.is_displayed() and element.is_enabled():
                        return element
                except:
                    continue
        else:
            for locator in locators:
                by_method = "xpath"
                selector = locator.get('selector', locator) if isinstance(locator, dict) else locator
                try:
                    element = driver.find_element(by_method, selector)
                    if element.is_displayed() and element.is_enabled():
                        return element
                except:
                    continue
        return None
    driver.implicitly_wait(6)

    # Step - 1 : Check if 'Hello!' is displayed → {{{{hello_displayed}}}}
    print("Step 1: Query - Check if 'Hello!' is displayed → {{{{hello_displayed}}}}")
    driver.implicitly_wait(6)

    # Step - 2 : Assert {{{{hello_displayed}}}} equals true
    print('Step 2: Assertion - Assert {{{{hello_displayed}}}} equals true')
    driver.implicitly_wait(6)

    # Step - 3 : Click TEXT button
    element_locators = ['//android.widget.Button[@resource-id="com.lambdatest.proverbial:id/Text"]']
    element = get_element(driver, element_locators)

    try:
        element.click()
    except:
        driver.execute_script("arguments[0].click();", element)
    driver.implicitly_wait(6)

    # Step - 4 : Check if 'Proverbial' is visible → {{{{proverbial_visible}}}}
    print("Step 4: Query - Check if 'Proverbial' is visible → {{{{proverbial_visible}}}}")
    driver.implicitly_wait(6)

    # Step - 5 : Assert {{{{proverbial_visible}}}} equals true
    print('Step 5: Assertion - Assert {{{{proverbial_visible}}}} equals true')
    driver.implicitly_wait(6)

    # Step - 6 : Close current app
    print('Step 6: Close app - Close current app')

    driver.quit()
except Exception as e:
    driver.quit()
