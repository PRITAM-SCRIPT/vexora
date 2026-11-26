"""D107: terminal branding (docs/02 section 1)."""

from __future__ import annotations

from io import StringIO
from pathlib import Path

from rich.console import Console

from vexora import __version__
from vexora.branding import (
    BANNER_ART,
    DEVELOPERS,
    TAGLINE,
    banner_text,
    render_banner,
    separator_text,
)


def test_banner_names_the_tool_credits_and_live_version() -> None:
    text = banner_text().plain
    assert BANNER_ART.splitlines()[0] in text
    assert "VEXORA" in text
    assert TAGLINE in text
    assert "Pritam" == DEVELOPERS
    assert DEVELOPERS in text
    # The banner must follow the package version, not a hard-coded string.
    assert f"Version: {__version__}" in text


def test_no_original_author_or_repository_identity_remains() -> None:
    """The independent edition carries only Pritam branding (D124).

    Regression: the banner, package metadata, README and license named the
    original author and repository after the fork was prepared for publication.
    """
    root = Path(__file__).resolve().parents[1]
    files = [
        *sorted((root / "src" / "vexora").rglob("*.py")),
        root / "README.md",
        root / "LICENSE",
        root / "pyproject.toml",
        root / "docs" / "02_CLI_UX.md",
    ]
    # Spelled in pieces so the guard does not itself keep the old names alive.
    forbidden = ("Ans" + "hul", "Ans" + "hulc001", "ans" + "hulc4444", "recon" + "kit")
    for path in files:
        text = path.read_text(encoding="utf-8").lower()
        for name in forbidden:
            assert name.lower() not in text, (path, name)


def test_separator_is_a_rule_not_a_table() -> None:
    assert set(separator_text().plain) == {"─"}


def test_render_banner_writes_to_the_given_console() -> None:
    stream = StringIO()
    console = Console(file=stream, force_terminal=False, width=100)
    render_banner(console)
    written = stream.getvalue()
    assert "VEXORA" in written
    assert __version__ in written
    assert "─" in written
