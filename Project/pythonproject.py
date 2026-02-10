from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support import expected_conditions as EC


# open webpage
# driver.get("https://www.google.com")

# # search for something
# search_box = driver.find_element(By.NAME, "q")
# search_box.send_keys("Hello Selenium")
# search_box.submit()

# print("Title:", driver.title)
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://deepai.org/chat")

driver.find_element(By.XPATH,".//textarea[@id=\"persistentChatbox\"]").send_keys("Hello!")
driver.find_element(By.XPATH,".//button[@id=\"chatSubmitButton\"]").click()

wait = WebDriverWait(driver, 30)  # up to 30 seconds
elem = wait.until(
    EC.presence_of_element_located((By.XPATH, ".//div[@class='outputBox']"))
)
print("How can I assist you today" in elem.text)
driver.quit()