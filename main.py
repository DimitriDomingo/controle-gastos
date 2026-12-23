def centavos_para_texto(total_centavos):
    reais = total_centavos // 100
    centavos = total_centavos % 100
    valor_format = f"R$ {reais},{centavos:02d}"

    return valor_format


def texto_para_centavos(texto):
    texto = texto.strip()
    lista_texto = texto.split(",")
    if not lista_texto[0].isdigit():
        raise ValueError("Valor inválido. Use o formato 25 ou 25,50") 
    
    if len(lista_texto) == 1:
        inteiro = int(texto)
        centavos = inteiro * 100
        total_centavos = centavos

    else:
        if len(lista_texto[1]) > 2:
            raise ValueError("Centavos devem conter no máximo 2 dígitos")
        if not lista_texto[0].isdigit() or not lista_texto[1].isdigit():
            raise ValueError("Valor inválido. Use o formato 25 ou 25,50")
        
        if len(lista_texto[1]) == 1:
            centavos = int(lista_texto[1] + "0")
        else:
            centavos = int(lista_texto[1])
        reais = int(lista_texto[0])
        reais_em_centavos = reais * 100
        total_centavos = reais_em_centavos + centavos

    if total_centavos <= 0:
        raise ValueError("O valor deve ser maior que zero")

    return total_centavos


def ler_valor():
    while True:
        texto = input("Digite o valor gasto: ")
        try:
            texto_em_centavos = texto_para_centavos(texto)

            return texto_em_centavos

            break

        except ValueError as erro:
            print(erro)

