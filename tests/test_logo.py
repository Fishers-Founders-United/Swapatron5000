import pathlib
import pytest

def test_logo_file_exists():
    """The repository should contain a kid‑friendly logo SVG."""
    logo_path = pathlib.Path(__file__).resolve().parents[1] / "logo.svg"
    assert logo_path.is_file(), "logo.svg is missing"
    # Ensure the file is not empty and looks like an SVG
    content = logo_path.read_text(encoding="utf-8")
    assert content.strip().startswith("<?xml"), "logo.svg does not appear to be a valid SVG"