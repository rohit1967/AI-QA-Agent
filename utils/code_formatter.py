def format_code(code):
    """
    Clean AI-generated Python code without changing
    its indentation or program structure.
    """

    if not code:
        return ""

    # Remove Markdown code fences
    code = code.replace("```python", "")
    code = code.replace("```", "")

    # Remove accidental leading/trailing whitespace
    code = code.strip()

    return code