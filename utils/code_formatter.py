def format_code(code):
    lines = code.splitlines()

    formatted = []
    indent = False

    for line in lines:
        stripped = line.strip()

        if stripped.startswith("with sync_playwright()"):
            indent = True
            formatted.append(stripped)
            continue

        if indent and stripped:
            formatted.append("    " + stripped)
        else:
            formatted.append(stripped)

    return "\n".join(formatted)