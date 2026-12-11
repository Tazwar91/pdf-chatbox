import pytest
from app.mathsafe import MathError, fmt, safe_eval


def test_house_price_example():
    assert safe_eval("40 + 2.1 * 70 - 1.5 * 5") == pytest.approx(179.5)
    assert fmt(safe_eval("(40 + 2.1*70 - 1.5*5) * 1000")) == "179,500"


def test_sigmoid():
    assert safe_eval("1/(1+exp(-0))") == 0.5


def test_rejects_code():
    for bad in ["__import__('os').system('ls')", "open('x')", "2**99999", "1/0", ""]:
        with pytest.raises(MathError):
            safe_eval(bad)
