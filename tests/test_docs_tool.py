from agent.documents.document import Document
from agent.documents.markdown_editor import MarkdownEditor


def test_update_services_section():
    text = """# HomeLab

## Services

Old services
"""

    editor = MarkdownEditor()

    updated = editor.replace_section(
        text=text,
        heading="Services",
        content="Docker\nTraefik",
    )

    assert "Docker" in updated
    assert "Traefik" in updated
    assert "Old services" not in updated