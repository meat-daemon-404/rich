import pytest

from rich.emoji import Emoji, NoEmoji

from .render import render


def test_no_emoji():
    with pytest.raises(NoEmoji):
        Emoji("ambivalent_bunny")


def test_str_repr():
    assert str(Emoji("pile_of_poo")) == "💩"
    assert repr(Emoji("pile_of_poo")) == "<emoji 'pile_of_poo'>"


def test_replace():
    assert Emoji.replace("my code is :pile_of_poo:") == "my code is 💩"


def test_render():
    render_result = render(Emoji("pile_of_poo"))
    assert render_result == "💩"


def test_variant():
    print(repr(Emoji.replace(":warning:")))
    assert Emoji.replace(":warning:") == "⚠"
    assert Emoji.replace(":warning-text:") == "⚠" + "\ufe0e"
    assert Emoji.replace(":warning-emoji:") == "⚠" + "\ufe0f"
    assert Emoji.replace(":warning-foo:") == ":warning-foo:"


def test_variant_non_default():
    render_result = render(Emoji("warning", variant="emoji"))
    assert render_result == "⚠" + "\ufe0f"


def test_emoji_replace_skips_regex_without_colon():
    from rich._emoji_replace import _emoji_replace

    called = False

    def fail_sub(*_args, **_kwargs):
        nonlocal called
        called = True
        raise AssertionError("_emoji_sub should not be called without a colon")

    assert _emoji_replace("plain text without colons", _emoji_sub=fail_sub) == "plain text without colons"
    assert not called
