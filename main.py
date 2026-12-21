def centavos_para_texto(total_centavos):
    reais = total_centavos // 100
    centavos = total_centavos % 100
    valor_format = f"R$ {reais},{centavos:02d}"

    return valor_format
