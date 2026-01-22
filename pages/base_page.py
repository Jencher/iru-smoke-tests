from selenium.webdriver import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from support.logger import logger


class Page:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 15)


    def open_url(self, url=''):
        print(f'Opening URL: {url}')
        logger.info(f'Opening URL: {url}')
        self.driver.get(url)


    def find_element(self, locator):
        return self.driver.find_element(*locator)


    def input_text(self, text, locator):
        e = self.wait_for_element_visible(locator)
        e.clear()
        e.send_keys(text)
        print(f'Inputting text: {text}')
        logger.info(f'Inputting text: {text}')


    def click(self, locator):
        logger.info('Clicking on {}'.format(locator))
        self.wait_for_element_clickable(locator)


    def wait_for_element_clickable(self, locator):
        e = self.wait.until(EC.element_to_be_clickable(locator), message=f'Element not clickable by {locator}')
        e.click()


    def wait_for_element_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator), message=f'Element not visible by {locator}')


    def wait_for_element_present(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator), message=f'Element not present by {locator}')


    def verify_url_contains_query(self, query):
        self.wait.until(EC.url_contains(query))