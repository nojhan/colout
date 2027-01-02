import copy
import io
import sys

import pytest

from colout import colout


@pytest.fixture
def run_colout(monkeypatch, capsys):
    monkeypatch.setattr(colout, "context", copy.deepcopy(colout.context))
    monkeypatch.setattr(sys, "path", sys.path[:])

    def run(*args):
        monkeypatch.setattr(sys, "argv", ["colout"] + list(args))
        monkeypatch.setattr(sys, "stdin", io.StringIO("pim pam poum\n"))
        colout.main()
        return capsys.readouterr().out

    return run


@pytest.mark.parametrize("args", [
    ("p", "red,green.red"),
    ("-e", "/", "-E", ":", "p", "red/green:red"),
])
def test_cycle_background(run_colout, args):
    assert run_colout("-c", *args) == (
        "\033[1;31mp\033[0mim \033[1;32;41mp\033[0mam \033[1;31mp\033[0moum\n"
    )


def test_make_colormap_preserves_pairs():
    assert colout.make_colormap("red,green.red") == ["red", "green.red"]


def test_cycle_indexed_colors(run_colout):
    assert run_colout("-c", "p", "17,18").startswith("\033[1;38;5;17mp\033[0m")


@pytest.mark.parametrize("colors, code", [
    ("red,green.unknown", "UnknownColor"),
    ("red,green.red.blue", "UnknownColor"),
    ("red.blue,17", "MixedModes"),
])
def test_invalid_colormap(run_colout, colors, code):
    with pytest.raises(SystemExit) as exc:
        run_colout("-c", "p", colors)
    assert exc.value.code == colout.error_codes[code]


def test_special_default_rejects_pairs(run_colout):
    with pytest.raises(SystemExit) as exc:
        run_colout("-d", "red.blue,green", "p", "hash")
    assert exc.value.code == colout.error_codes["UnknownColor"]
