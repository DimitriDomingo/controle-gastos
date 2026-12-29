from main import (centavos_para_texto,texto_para_centavos)
import pytest


def test_centavos_para_texto():
    texto_a = centavos_para_texto(2505)
    texto_b = centavos_para_texto(2550)
    texto_c = centavos_para_texto(5)
    texto_d = centavos_para_texto(0)
    texto_e = centavos_para_texto(105)

    assert texto_a == "R$ 25,05"
    assert texto_b == "R$ 25,50"
    assert texto_c == "R$ 0,05"
    assert texto_d == "R$ 0,00"
    assert texto_e == "R$ 1,05"


def test_texto_para_centavos():
    texto_a = texto_para_centavos("25")
    texto_b = texto_para_centavos("25,10")
    texto_c = texto_para_centavos(" 25,5 ")
    texto_d = texto_para_centavos("25,3")

    assert texto_a == 2500
    assert texto_b == 2510
    assert texto_c == 2550
    assert texto_d == 2530


def test_texto_para_centavos_invalido():
    with pytest.raises(ValueError):
        texto_para_centavos("25,505")

    with pytest.raises(ValueError):
        texto_para_centavos("25,-5")

    with pytest.raises(ValueError):
        texto_para_centavos("-10")

    with pytest.raises(ValueError):
        texto_para_centavos("25,")

    with pytest.raises(ValueError):
        texto_para_centavos("0")

    with pytest.raises(ValueError, match="formato"):
        texto_para_centavos("abc")

    with pytest.raises(ValueError):
        texto_para_centavos("25,50,99")