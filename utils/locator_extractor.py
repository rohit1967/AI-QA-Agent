from bs4 import BeautifulSoup
from utils.locator_ranker import get_best_locator


def classify_inputs(html):

    soup = BeautifulSoup(html, "html.parser")

    result = {}

    inputs = soup.find_all("input")

    for inp in inputs:

        locator = get_best_locator(inp)

        input_type = inp.get("type", "").lower()
        input_name = inp.get("name", "").lower()
        placeholder = inp.get("placeholder", "").lower()

        if (
            input_name == "username"
            or "username" in placeholder
            or "user" in placeholder
        ):
            result["username"] = locator

        elif input_type == "password":
            result["password"] = locator

        elif input_type == "hidden":
            result["hidden"] = locator

    return result


def classify_buttons(html):

    soup = BeautifulSoup(html, "html.parser")

    result = {}

    buttons = soup.find_all("button")

    for button in buttons:

        text = button.get_text(strip=True).lower()

        if "login" in text:

            result["login_button"] = get_best_locator(button)

    return result