def format_code(code):

    lines = code.splitlines()

    formatted = []
    inside_with = False

    for line in lines:

        stripped = line.strip()

        if not stripped:
            formatted.append("")
            continue

        # Remove markdown code fences
        if stripped.startswith("```"):
            continue

        formatted.append(stripped)

        if stripped == "with sync_playwright() as p:":
            inside_with = True
            continue

    # Indent everything after the with block
    result = []
    inside_with = False

    for line in formatted:

        if line == "with sync_playwright() as p:":
            result.append(line)
            inside_with = True
            continue

        if inside_with:
            result.append("    " + line)
        else:
            result.append(line)

    return "\n".join(result)