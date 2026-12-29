import sqlite3
from datetime import date

from database import (
    criar_tabelas,
    adicionar_categoria,
    adicionar_gasto,
    listar_gastos,
    listar_categorias,
    total_por_categoria,
)

CAMINHO_BANCO = "gastos.db"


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

    if len(lista_texto) > 2:
        raise ValueError("Valor inválido. Use o formato 25 ou 25,50") 
    
    if len(lista_texto) == 1:
        inteiro = int(texto)
        total_centavos = inteiro * 100

    else:
        if len(lista_texto[1]) > 2:
            raise ValueError("Centavos devem conter no máximo 2 dígitos")
        if not lista_texto[1].isdigit():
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
            centavos = texto_para_centavos(texto)

            return centavos

        except ValueError as erro:
            print(erro)



def ler_texto(pergunta):
    while True:
        texto = input(pergunta).strip()
        if texto:
            return texto
        print("Este campo não pode ficar vazio")


def ler_data():
    while True:
        texto = input("Data (AAAA-MM-DD, Enter para hoje): ").strip()
        if texto == "":
            return date.today().isoformat()
        try:
            data = date.fromisoformat(texto)
            return data.isoformat()
        except ValueError:
            print("Data inválida. Use o formato 2026-12-23")


def ler_inteiro(pergunta):
    while True:
        texto = input(pergunta).strip()
        if texto.isdigit():
            return int(texto)
        print("Digite apenas números")


def opcao_adicionar_categoria():
    nome = ler_texto("Nome da categoria: ")
    try:
        novo_id = adicionar_categoria(CAMINHO_BANCO, nome)
        print(f"Categoria '{nome}' criada com o id {novo_id}")
    except sqlite3.IntegrityError:
        print(f"A categoria '{nome}' já existe")


def opcao_adicionar_gasto():
    categorias = listar_categorias(CAMINHO_BANCO)
    if not categorias:
        print("Nenhuma categoria cadastrada")
        return
    descricao = ler_texto("Descrição: ")
    valor = ler_valor()
    data = ler_data()
    for id_categoria, nome in categorias:
        print(f"{id_categoria} | {nome}")
    categoria_id = ler_inteiro("Id da categoria: ")
    try:
        adicionar_gasto(CAMINHO_BANCO, descricao, valor, data, categoria_id)
        print("Gasto adicionado")
    except sqlite3.IntegrityError:
        print(f"Não existe categoria com o id {categoria_id}")


def opcao_listar_gastos():
    gastos = listar_gastos(CAMINHO_BANCO)
    if not gastos:
        print("Nenhum gasto cadastrado")
        return
    for id_gasto, descricao, valor, data, categoria in gastos:
        print(f"{id_gasto} | {data} | {descricao} | {categoria} | {centavos_para_texto(valor)}")


def opcao_total_por_categoria():
    totais = total_por_categoria(CAMINHO_BANCO)
    if not totais:
        print("Nenhuma categoria cadastrada")
        return
    for nome, total in totais:
        print(f"{nome}: {centavos_para_texto(total)}")


def menu():
    criar_tabelas(CAMINHO_BANCO)
    while True:
        print()
        print("=== Controle de Gastos ===")
        print("1 - Adicionar categoria")
        print("2 - Adicionar gasto")
        print("3 - Listar gastos")
        print("4 - Total por categoria")
        print("0 - Sair")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            opcao_adicionar_categoria()
        elif opcao == "2":
            opcao_adicionar_gasto()
        elif opcao == "3":
            opcao_listar_gastos()
        elif opcao == "4":
            opcao_total_por_categoria()
        elif opcao == "0":
            print("Até mais!")
            break
        else:
            print("Opção inválida")


if __name__ == "__main__":
    menu()
