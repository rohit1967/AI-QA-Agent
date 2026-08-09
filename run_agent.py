from utils.page_analyzer import get_page_html
from utils.locator_extractor import classify_inputs
from utils.locator_extractor import classify_buttons
from utils.locator_prompt_builder import build_prompt
from utils.code_validator import validate_code
from ai.ollama_generator import generate_test_cases
from utils.element_classifier import classify_elements
from utils.syntax_validator import validate_python
from utils.code_validator import validate_code


print("=== AI QA Agent ===\n")

url = input("Enter URL: ")

print("\nDEBUG URL:")
print(repr(url))

print("\nExtracting page HTML...")
url = url.strip()

if url.startswith("["):
    print("❌ Please enter a plain URL, not a Markdown link.")
    exit()

print("\nExtracting page HTML...")
html = get_page_html(url)
elements = classify_elements(html)
print("HTML extracted successfully!")

print("\nAnalyzing inputs...")
inputs = classify_inputs(html)
username_locator = "input[name='username']"
password_locator = "input[name='password']"
button_locator = "button[type='submit']"

for key, value in inputs.items():
    print(f"\n{key}:")
    print(value)

print("\nAnalyzing buttons...")
buttons = classify_buttons(html)

print("\nBuilding AI prompt...")
username_locator = inputs.get("username", "")
password_locator = inputs.get("password", "")
button_locator = buttons.get("login_button", "")

prompt = build_prompt(
    url,
    username_locator,
    password_locator,
    button_locator,
    elements
)
print("\n========== AI PROMPT ==========\n")
print(prompt)
print("Generating Playwright code using Ollama...")

attempt = 1
is_valid = False
generated_code = ""

while attempt <= 3:

    generated_code = generate_test_cases(prompt)

    generated_code = generated_code.replace("```python", "")
    generated_code = generated_code.replace("```", "")
    generated_code = generated_code.strip()

    from utils.code_formatter import format_code
    generated_code = format_code(generated_code)

    # Check Python syntax first
    ok, syntax_error = validate_python(generated_code)

    if not ok:
        print(f"Attempt {attempt} failed: Syntax Error -> {syntax_error}")
        attempt += 1
        continue

    # Validate Playwright code
    is_valid, error = validate_code(
        generated_code,
        url,
        username_locator,
        password_locator,
        button_locator
    )

    if is_valid:
        print(f"\n✅ Valid code generated on Attempt {attempt}")
        break

    print(f"Attempt {attempt} failed: {error}")
    attempt += 1

if not is_valid:
    print("\n❌ Invalid code detected!")
    print(f"Reason: {error}")
    exit()

print("\nGenerated Code:\n")
print(generated_code)

with open(
    "generated_tests/agent_generated_test.py",
    "w",
    encoding="utf-8"
) as file:
    file.write(generated_code)

print("\n✅ Code saved to generated_tests/agent_generated_test.py")

print("\nDetected Buttons:")

for key, value in buttons.items():
    print(f"\n{key}:")
    print(value)

print("\n🎉 Agent execution completed!")