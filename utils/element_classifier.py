from bs4 import BeautifulSoup


def classify_elements(html):

    soup = BeautifulSoup(html, "html.parser")

    result = {
        "inputs": [],
        "buttons": [],
        "dropdowns": [],
        "checkboxes": [],
        "radio_buttons": [],
        "textareas": [],
        "links": []
    }

    # Inputs
    for inp in soup.find_all("input"):
        result["inputs"].append(inp)

    # Buttons
    for btn in soup.find_all("button"):
        result["buttons"].append(btn)

    # Dropdowns
    for select in soup.find_all("select"):
        result["dropdowns"].append(select)

    # Checkboxes
    for checkbox in soup.find_all("input", {"type": "checkbox"}):
        result["checkboxes"].append(checkbox)

    # Radio buttons
    for radio in soup.find_all("input", {"type": "radio"}):
        result["radio_buttons"].append(radio)

    # Textareas
    for textarea in soup.find_all("textarea"):
        result["textareas"].append(textarea)

    # Links
    for link in soup.find_all("a"):
        result["links"].append(link)

    return result