from utils.locator_extractor import classify_buttons

with open(
    "reports/orangehrm.html",
    "r",
    encoding="utf-8"
) as file:

    html = file.read()

result = classify_buttons(html)

print("\nDetected Buttons:\n")

for key, value in result.items():

    print(key)
    print(value)