import importlib.util
import sys
from pathlib import Path
from unittest.mock import Mock

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "wine-data-analysis.py"


def load_wine_analysis():
    spec = importlib.util.spec_from_file_location("wine_data_analysis", SCRIPT)
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    original_argv = sys.argv
    try:
        sys.argv = ["wine-data-analysis.py"]
        spec.loader.exec_module(module)
    finally:
        sys.argv = original_argv
    return module


def test_maybe_show_closes_figures_without_display(monkeypatch):
    wine = load_wine_analysis()
    monkeypatch.setattr(wine, "SHOW", False)
    show = Mock()
    close = Mock()
    monkeypatch.setattr(wine.plt, "show", show)
    monkeypatch.setattr(wine.plt, "close", close)

    wine.maybe_show()

    show.assert_not_called()
    close.assert_called_once_with("all")


def test_maybe_show_displays_when_enabled(monkeypatch):
    wine = load_wine_analysis()
    monkeypatch.setattr(wine, "SHOW", True)
    show = Mock()
    close = Mock()
    monkeypatch.setattr(wine.plt, "show", show)
    monkeypatch.setattr(wine.plt, "close", close)

    wine.maybe_show()

    show.assert_called_once_with()
    close.assert_called_once_with("all")
