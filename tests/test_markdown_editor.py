from agent.documents.markdown_editor import MarkdownEditor


def test_replace_section():
    text = """# HomeLab

## Hardware

Old hardware

## Services

Old services

## Network

Old network
"""

    editor = MarkdownEditor()

    updated = editor.replace_section(
        text=text,
        heading="Services",
        content="Docker\nPi-hole\nTraefik",
    )

    expected = """# HomeLab

## Hardware

Old hardware

## Services

Docker
Pi-hole
Traefik

## Network

Old network"""

    assert updated == expected