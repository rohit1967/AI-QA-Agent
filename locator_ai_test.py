from utils.locator_prompt_builder import build_prompt
from ai.locator_based_generator import generate_code

prompt = build_prompt()

result = generate_code(prompt)

print(result)