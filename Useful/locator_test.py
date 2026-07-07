from utils.locator_extractor import extract_locators

with open(
    "reports/orangehrm.html",
    "r",
    encoding="utf-8"
) as file:

    html = file.read()

result = extract_locators(html)

print("\nDetected Locators:\n")

for key, value in result.items():

    print(f"{key}: {value}")