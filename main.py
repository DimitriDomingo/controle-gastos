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
        reais = int(lista_texto[0])
        reais_a = reais * 100
        centavos = int(lista_texto[1])
        total_centavos = reais_a + centavos

    return total_centavos
