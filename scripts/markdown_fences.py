"""Recognize fenced code once for both lint and structure checks."""

import re


def split_fences(text):
    """Return prose with original line numbers and the verbatim code blocks."""
    lines = text.split("\n")
    blocks = []
    marker = None
    for index, line in enumerate(lines):
        match = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if marker is None:
            if not match:
                continue
            # Backtick fences cannot have a backtick in the info string.
            if match[1][0] == "`" and "`" in match[2]:
                continue
            marker = match[1]
            start = index
        elif match and match[1].startswith(marker) and not match[2].strip(" \t\r"):
            blocks.append("\n".join(lines[start:index + 1]))
            lines[start:index + 1] = [""] * (index + 1 - start)
            marker = None
    if marker is not None:
        # An unclosed fence protects the rest of the document.
        blocks.append("\n".join(lines[start:]))
        lines[start:] = [""] * (len(lines) - start)
    return "\n".join(lines), blocks
