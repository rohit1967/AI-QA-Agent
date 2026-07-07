from ai.ollama_generator import generate_test_cases
from utils.code_validator import validate_code

story = input("Enter User Story: ")

# Generate code using AI
result = generate_test_cases(story)

# Remove markdown if AI returns it
result = result.replace("```python", "")
result = result.replace("```", "")

# Validate generated code
is_valid, error = validate_code(result)

if not is_valid:
    print(f"\n❌ Invalid code generated!")
    print(f"Found forbidden pattern: {error}")
    exit()

# Save generated code
with open(
    "generated_tests/generated_test.py",
    "w",
    encoding="utf-8"
) as file:
    file.write(result)

print("\n✅ Test generated successfully!")
print("📄 Saved to generated_tests/generated_test.py")