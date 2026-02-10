
import pytest
import sys
import os
import time





# Add Project root to sys.path
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from Chatbot_Framework.Pages.Chatbot_Page import ChatbotPage


# def test_greeting(driver):
#     tc_no = "1_00"
#     chatbot = ChatbotPage(driver)
#     chatbot.send_message("Hello")
#     reply = chatbot.get_last_reply()
    



# @pytest.mark.parametrize("question,expected_keywords", [
#     ("What is your name?", ["ai", "i'm a large language mode"]),
#     ("Tell me a joke", ["joke for you"]),
#     ("Bye", ["bye", "goodbye"])
# ])
def test_delete_question(driver):
    tc_no = "1_00"
    chatbot=ChatbotPage(driver)
    chatbot.send_message("Hello")
    time.sleep(5)
    chatbot.delete()
    time.sleep(2)
    
    assert chatbot.isquestionavailable(), "❌ Input box still visible after delete!"
    
