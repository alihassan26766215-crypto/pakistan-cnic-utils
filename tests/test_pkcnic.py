import pytest
import pkcnic


def test_clean():
    assert pkcnic.clean("35202-1234567-1") == "3520212345671"


def test_valid():
    assert pkcnic.is_valid("35202-1234567-1")
    assert pkcnic.is_valid("3520212345671")


def test_invalid():
    assert not pkcnic.is_valid("123")
    assert not pkcnic.is_valid("0000000000000")
    assert not pkcnic.is_valid("0520212345671")


def test_format():
    assert pkcnic.format_cnic("3520212345671") == "35202-1234567-1"
    with pytest.raises(ValueError):
        pkcnic.format_cnic("abc")


def test_gender():
    assert pkcnic.gender("35202-1234567-1") == "male"
    assert pkcnic.gender("35202-1234567-2") == "female"


def test_mask():
    assert pkcnic.mask("35202-1234567-1") == "*****-****567-1"
