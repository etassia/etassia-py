"""Engine render options through the FFI: built-in themes, notation, and
Unported fallback for options the native engine cannot reproduce."""

from __future__ import annotations

import pytest

from etassia import RenderError, Unported, render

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
