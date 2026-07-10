class MarkdownEditor:
    """Provides operations for editing Markdown documents."""

    def _find_section_bounds(
        self,
        lines: list[str],
        heading: str,
    ) -> tuple[int, int]:
        """
        Return the start and end line indexes of a section body.

        The start index is the first line after the heading.
        The end index is the line before the next level-2 heading,
        or the end of the document.
        """

        target = f"## {heading}"

        heading_index = None

        for i, line in enumerate(lines):
            if line.strip() == target:
                heading_index = i
                break

        if heading_index is None:
            raise ValueError(f"Section '{heading}' not found.")

        start = heading_index + 1
        end = len(lines)

        for i in range(start, len(lines)):
            if lines[i].startswith("## "):
                end = i
                break

        return start, end

    def replace_section(
        self,
        *,
        text: str,
        heading: str,
        content: str,
    ) -> str:
        """
        Replace the contents of a level-2 Markdown section.
        """

        lines = text.splitlines()

        start, end = self._find_section_bounds(lines, heading)

        replacement = ["", *content.splitlines(), ""]

        new_lines = (
            lines[:start]
            + replacement
            + lines[end:]
        )

        return "\n".join(new_lines)