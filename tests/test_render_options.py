"""Engine render options through the FFI: built-in themes, notation, and
Unported fallback for options the native engine cannot reproduce."""

from __future__ import annotations

import hashlib
import json

import pytest

from etassia import RenderError, Unported, render, version

FLOWCHART = "flowchart TD\n  A[Start] --> B[End]\n"
PLANTUML = "@startuml\nAlice -> Bob : hello\n@enduml\n"


def test_theme_option_matches_the_ruby_dark_palette(engine) -> None:  # noqa: ARG001
    svg = render(FLOWCHART, options={"theme": "dark"})
    assert 'fill="#2d2d30"' in svg


def test_plantuml_notation_is_rendered_natively(engine) -> None:  # noqa: ARG001
    svg = render(PLANTUML, options={"notation": "plantuml"})
    assert svg.startswith("<svg")


def test_unsupported_layout_engine_raises_unported(engine) -> None:  # noqa: ARG001
    with pytest.raises(Unported):
        render(FLOWCHART, options={"layout_engine": "elk"})


def test_unknown_theme_raises_unported(engine) -> None:  # noqa: ARG001
    with pytest.raises(Unported):
        render(FLOWCHART, options={"theme": "does-not-exist"})


def test_invalid_options_json_raises_render_error(engine) -> None:  # noqa: ARG001
    with pytest.raises(RenderError):
        render(FLOWCHART, options={"verbose": "not-a-bool"})


def test_version_reports_the_triple(engine) -> None:  # noqa: ARG001
    info = version()
    assert info["document"] == "0.2"
    assert info["layout_engine"] == "elkr"
    assert info["algorithm"] == "layered"
    assert info["renderer"] == "etassia"
    assert info["triple"]["layout_engine"]["name"] == "elkr"


def test_dot_notation_is_rendered_natively(engine) -> None:  # noqa: ARG001
    dot = 'digraph G {\n  A [label="Start"];\n  A -> B;\n}\n'
    svg = render(dot)
    assert svg.startswith("<svg")
    assert "Start" in svg


def test_metadata_option_injects_hash_and_triple(engine) -> None:  # noqa: ARG001
    plain = render(FLOWCHART)
    svg = render(FLOWCHART, options={"metadata": True})
    assert "data-etassia-svg-sha256=" in svg
    assert "data-etassia-version-triple=" in svg
    assert f'data-etassia-svg-sha256="{hashlib.sha256(plain.encode()).hexdigest()}"' in svg
    assert "data-etassia-svg-sha256=" not in plain
    assert '"document":"0.2"' in svg or "&quot;document&quot;:&quot;0.2&quot;" in svg
