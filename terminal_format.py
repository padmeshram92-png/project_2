"""Format simple Markdown responses for readable terminal output."""

import re
import textwrap


def format_response(text, width=78):
    """Wrap paragraphs and lists while preserving Markdown structure."""
    rendered = []
    paragraph = []

    def flush_paragraph():
        if paragraph:
            content = clean_inline(" ".join(paragraph))
            rendered.extend(textwrap.wrap(content, width=width) or [content])
            paragraph.clear()

    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            flush_paragraph()
            if rendered and rendered[-1] != "":
                rendered.append("")
            continue

        heading = re.match(r"^#{1,6}\s+(.+)$", line)
        if heading:
            flush_paragraph()
            if rendered and rendered[-1] != "":
                rendered.append("")
            title = clean_inline(heading.group(1))
            rendered.extend(textwrap.wrap(title, width=width) or [title])
            rendered.append("")
            continue

        item = re.match(r"^(\s*)([-*+]\s+|\d+[.)]\s+)(.+)$", raw_line)
        if item:
            flush_paragraph()
            indent = "  " if item.group(1) else ""
            marker = item.group(2).strip()
            content = clean_inline(item.group(3))
            initial = f"{indent}{marker} "
            wrapped = textwrap.wrap(
                content,
                width=width,
                initial_indent=initial,
                subsequent_indent=" " * len(initial),
            )
            rendered.extend(wrapped or [initial.rstrip()])
            continue

        paragraph.append(line)

    flush_paragraph()
    while rendered and rendered[-1] == "":
        rendered.pop()
    return "\n".join(rendered)


def clean_inline(text):
    """Remove common inline Markdown markers without losing their text."""
    text = re.sub(r"`([^`]*)`", r"\1", text)
    text = re.sub(r"\*\*(.*?)\*\*|__(.*?)__", lambda m: m.group(1) or m.group(2), text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)|(?<!_)_([^_]+)_(?!_)",
                  lambda m: m.group(1) or m.group(2), text)
    return text
