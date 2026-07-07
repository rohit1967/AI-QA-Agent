from utils.locator_extractor import classify_inputs

with open(
    "reports/orangehrm.html",
    "r",
    encoding="utf-8"
) as file:

    html = file.read()

result = classify_inputs(html)

print("\nDetected Elements:\n")

for key, value in result.items():

    print(f"{key}:")
    print(value)
    print()