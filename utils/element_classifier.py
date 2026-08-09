from bs4 import BeautifulSoup


def classify_elements(html):

    soup = BeautifulSoup(html, "html.parser")

    elements = {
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
        elements["inputs"].append(inp)

    # Buttons
    for btn in soup.find_all("button"):
        elements["buttons"].append(btn)

    # Dropdowns
    for select in soup.find_all("select"):
        elements["dropdowns"].append(select)

    # Checkboxes
    for checkbox in soup.find_all("input", {"type": "checkbox"}):
        elements["checkboxes"].append(checkbox)

    # Radio buttons
    for radio in soup.find_all("input", {"type": "radio"}):
        elements["radio_buttons"].append(radio)

    # Textareas
    for textarea in soup.find_all("textarea"):
        elements["textareas"].append(textarea)

    # Links
    for link in soup.find_all("a"):
        elements["links"].append(link)

    return elements