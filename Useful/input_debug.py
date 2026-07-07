from utils.locator_extractor import extract_inputs

with open(
    "reports/orangehrm.html",
    "r",
    encoding="utf-8"
) as file:

    html = file.read()

inputs = extract_inputs(html)

for i, inp in enumerate(inputs, start=1):
    print(f"\nInput {i}:")
    print(inp)