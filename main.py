def centavos_para_texto(total_centavos):
    reais = total_centavos // 100
    centavos = total_centavos % 100
    valor_format = f"R$ {reais},{centavos:02d}"

    return valor_format


def texto_para_centavos(texto):
    lista_texto = texto.split(",")
    if len(lista_texto) == 1:
        inteiro = int(texto)
        centavos = inteiro * 100

        return centavos
    else:
        if len(lista_texto[1]) == 1:
            centavos = int(lista_texto[1] + "0")
        else:
            centavos = int(lista_texto[1])
        reais = int(lista_texto[0])
        reais_em_centavos = reais * 100
        total_centavos = reais_em_centavos + centavos

    return total_centavos
