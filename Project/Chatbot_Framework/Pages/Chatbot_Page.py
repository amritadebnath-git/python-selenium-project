from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ChatbotPage:
    def __init__(self, driver):
        self.driver = driver
        self.input_area = (By.XPATH,".//textarea[@id=\"persistentChatbox\"]")        # adjust selectors for your chatbot
        self.send_button = (By.XPATH,".//button[@id=\"chatSubmitButton\"]")
        self.chat_area = (By.XPATH, ".//div[@class='outputBox']")
        self.delete_button = (By.XPATH, ".//div[@class='outputBox']//button[text()='Delete']")
        self.input_box= (By.XPATH, ".//div[@class=\"chatbox-wrapper\"]")


    def send_message(self, message):
        input_el = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((self.input_area))
        )
        input_el.clear()
        input_el.send_keys(str(message))

        send_el = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((self.send_button))
        )
        send_el.click()
        # box = self.driver.find_element(*self.input_box)
        # box.send_keys(message)
        # self.driver.find_element(*self.send_button).click()

    def get_last_reply(self):
        try:
            # wait up to 10 seconds for any non-empty message in chat area
            element = WebDriverWait(self.driver, 10).until(
                lambda d: d.find_element(*self.chat_area).text.strip() != "" and d.find_element(*self.chat_area)
            )
            print("Returned object: element.text")
            return element.text
        except:
            return ""
    
    def delete(self):
        delete_el = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((self.delete_button))
        )
        delete_el.click()

    def isquestionavailable(self,timeout=10):
        try:
            WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located((self.input_box)))
            return True
        except:
            return False
        




