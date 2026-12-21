from main import (centavos_para_texto,)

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