from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from webdriver_manager.firefox import GeckoDriverManager
import time

# ── Configuration ────────────────────────────────────────────────────────────
FIREFOX_PROFILE = "C:/Users/t_wit/AppData/Local/Mozilla/Firefox/Profiles/t029bz99.default-release"
TARGET          = '"Lexi Freakydeaky 高纹垈 (Gāo Jí Huò) Böhler 🦅🇺🇸🫦🖕👮🏼🍒"'
MESSAGE         = "I love you my small autist"
NUMBER_OF_TIMES = 3        # Number of times to send the message
WAIT_TIMEOUT    = 5        # Seconds to wait for elements to load
TIMEOUT_BETWEEN = 60       # Seconds to wait between messages
# ─────────────────────────────────────────────────────────────────────────────

# Load Firefox with existing profile (preserves cookies / WhatsApp session)
options = webdriver.FirefoxOptions()
options.add_argument("--profile")
options.add_argument(FIREFOX_PROFILE)

service = Service(GeckoDriverManager().install())
driver  = webdriver.Firefox(service=service, options=options)

# Open WhatsApp Web
driver.get("https://web.whatsapp.com/")

wait = WebDriverWait(driver, WAIT_TIMEOUT)

# Find and click the target contact
contact_path = f'//span[contains(@title,{TARGET})]'
contact = wait.until(EC.presence_of_element_located((By.XPATH, contact_path)))
contact.click()

# Find the message input box
message_box = wait.until(EC.presence_of_element_located(
    (By.XPATH, '//div[@contenteditable="true"][@data-tab="10"]')
))
message_box.click()

#Write messages
for _ in range(NUMBER_OF_TIMES):
    time.sleep(TIMEOUT_BETWEEN)
    for i in range(len(MESSAGE)):
        message_box.send_keys(MESSAGE[i])
    message_box.send_keys(Keys.ENTER)
    time.sleep(0.1)
