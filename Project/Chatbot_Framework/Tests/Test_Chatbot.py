# import pytest
# import sys
# import os
# from pytest_html import extras

# # Add Project root to sys.path
# project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
# if project_root not in sys.path:
#     sys.path.insert(0, project_root)


# from Chatbot_Framework.Pages.Chatbot_Page import ChatbotPage

# def test_greeting(driver,request):
#     chatbot = ChatbotPage(driver)
#     chatbot.send_message("Hello")
#     reply = chatbot.get_last_reply()
#     try:
#         assert "aaa" in reply.lower() or "bbb" in reply.lower()
#     except AssertionError:
#         # Screenshot on failure of this *row*
#         os.makedirs("Screenshots", exist_ok=True)
#         driver.save_screenshot(f"Screenshots/greeting_failed.png")
#         if "pytest_html" in request.config.pluginmanager.list_name_plugin():
#             extra = getattr(request.node, "extra", [])
#             extra.append(extras.image(f"Screenshots/greetings_failed.png"))
#             request.node.extra = extra
#         raise


# @pytest.mark.parametrize("question,expected_keywords", [
#     ("What is your name?", ["ai","I'm a large language mode"]),
#     ("Tell me a joke", ["joke for you"]),
#     ("Bye", ["bye", "goodbye"])
# ])
# def test_chatbot_responses(driver, request, question, expected_keywords):
#     chatbot = ChatbotPage(driver)
#     chatbot.send_message(question)
#     reply = chatbot.get_last_reply()
#     try:
#         assert any(word in reply.lower() for word in expected_keywords)
#     except AssertionError:
#         # Screenshot on failure of this *row*
#         os.makedirs("Screenshots", exist_ok=True)
#         driver.save_screenshot(f"Screenshots/{question}_failed.png")
#         if "pytest_html" in request.config.pluginmanager.list_name_plugin():
#             extra = getattr(request.node, "extra", [])
#             extra.append(extras.image(f"Screenshots/{question}_failed.png"))
#             request.node.extra = extra
#         raise

import pytest
import sys
import os
import time




# Add Project root to sys.path
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from Chatbot_Framework.Pages.Chatbot_Page import ChatbotPage


# def test_greeting(driver, tc_no):
#     chatbot = ChatbotPage(driver)
#     chatbot.send_message("Hello")
#     reply = chatbot.get_last_reply()
#     assert "aaa" in reply.lower() or "bbb" in reply.lower()



# @pytest.mark.parametrize("question,expected_keywords", [
#     ("What is your name?", ["ai", "i'm a large language mode"]),
#     ("Tell me a joke", ["joke for you"]),
#     ("Bye", ["bye", "goodbye"])
# ])
def test_chatbot_responses(driver, tc_no, question, expected_keywords):
    chatbot = ChatbotPage(driver)
    chatbot.send_message(question)
    time.sleep(10)
    reply = chatbot.get_last_reply()
    print("Returend output:", reply)
    assert any(word in reply.lower() for word in expected_keywords)