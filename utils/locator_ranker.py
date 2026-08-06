def get_best_locator(element):

    # Highest priority
    if element.get("id"):
        return f"#{element['id']}"

    # Second priority
    if element.get("name"):
        return f"{element.name}[name='{element['name']}']"

    # Third priority
    if element.get("aria-label"):
        return f"{element.name}[aria-label='{element['aria-label']}']"

    # Fourth priority
    if element.get("placeholder"):
        return f"{element.name}[placeholder='{element['placeholder']}']"

    # Fifth priority
    if element.get("class"):
        classes = ".".join(element["class"])
        return f"{element.name}.{classes}"

    # Fallback
    return element.name