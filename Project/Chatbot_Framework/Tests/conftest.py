import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pytest_html import extras
import os
import openpyxl
import re



@pytest.fixture
def driver():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.get("https://deepai.org/chat")   # change to your chatbot’s URL
    

    driver.maximize_window()
    yield driver
    driver.quit()

# @pytest.fixture
# def log_html(request):
#     """
#     Fixture that returns a callable to log messages in pytest-html report.
#     Usage: log_html("Your message")
#     """
#     def _log(message):
#         if "pytest_html" in request.config.pluginmanager.list_name_plugin():
#             extra = getattr(request.node, "extra", [])
#             extra.append(extras.text(message))
#             request.node.extra = extra
#     return _log




@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Attach screenshot to HTML report if a test fails."""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        # only run if our driver fixture was used
        driver = item.funcargs.get("driver")
        tc_no = item.funcargs.get("tc_no")
        if driver:
            os.makedirs("Screenshots", exist_ok=True)
            safe_tc = re.sub(r'[^A-Za-z0-9_]+', '_', str(tc_no or item.name))
            screenshot_path = f"Screenshots/{safe_tc}.png"
            driver.save_screenshot(screenshot_path)

            # Embed screenshot in HTML report
            if hasattr(report, "extra"):
                extra = report.extra
            else:
                extra = []

            from pytest_html import extras
            extra.append(extras.image(screenshot_path))   # 👈 add image here
            report.extra = extra



def read_excel(file_path):
    workbook = openpyxl.load_workbook(file_path)
    sheet = workbook.active
    data = []
    for row in sheet.iter_rows(min_row=2, values_only=True):  # skip header
        if not row or len(row) < 3 or all(c is None for c in row[:3]):
            continue

        tc_no = row[0]
        question = row[1]
        keywords = row[2]
      
        keywords_list = [str(k).strip() for k in str(keywords).split(",")]
        data.append((tc_no, question, keywords_list))
    return data

def pytest_generate_tests(metafunc):
    if {"tc_no", "question", "expected_keywords"} <= set(metafunc.fixturenames):
        test_data = read_excel("DataSheetForTesting.xlsx")
        metafunc.parametrize("tc_no,question,expected_keywords", test_data)

