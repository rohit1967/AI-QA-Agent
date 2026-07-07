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
            result["hidden"] = "input[name='hidden']"

    return result


def classify_buttons(html):

    buttons = re.findall(
        r'<button[^>]*>.*?</button>',
        html,
        re.IGNORECASE | re.DOTALL
    )

    result = {}

    for button in buttons:

        if "login" in button.lower():
           result["login_button"] = "button[type='submit']"

    return result