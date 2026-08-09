from bs4 import BeautifulSoup
from utils.locator_ranker import get_best_locator


import re

def classify_inputs(html):

    inputs = re.findall(
        r'<input[^>]*>',
        html,
        re.IGNORECASE
    )

    result = {}

    for inp in inputs:

        if 'name="username"' in inp.lower():
            result["username"] = "input[name='username']"

        elif 'type="password"' in inp.lower():
            result["password"] = "input[name='password']"

        elif 'type="hidden"' in inp.lower():
            result["hidden"] = "input[name='_token']"

    return result


import re

def classify_buttons(html):

    buttons = re.findall(
        r'<button[^>]*>',
        html,
        re.IGNORECASE
    )

    result = {}

    for button in buttons:

        # Prefer a stable locator
        if 'type="submit"' in button.lower():
            result["login_button"] = "button[type='submit']"

    return result