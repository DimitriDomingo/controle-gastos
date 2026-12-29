# Sistema de Controle de Gastos

Este programa guarda os dados dos seus gastos em um banco de dados, podendo te entregar o total por categoria, este sistema roda em terminal.

O programa foi feito utilizando Python, SQLite3 e pytest para os testes automatizados.

Criei este sistema para praticar chave estrangeira, JOIN e GROUP BY.

## Como Rodar

Para rodar você vai precisar de dois programas instalados no seu computador:
- Python
- Git

```
git clone https://github.com/DimitriDomingo/controle-gastos.git
```

```
cd controle-gastos
```

```
python main.py
```

## Exemplo de uso

Listando os gastos:

```
1 | 2026-12-22 | Compras da semana | Mercado | R$ 187,40
2 | 2026-12-23 | Gasolina | Transporte | R$ 150,00
3 | 2026-12-27 | Padaria | Mercado | R$ 23,90
```

Total por categoria:

```
Mercado: R$ 211,30
Transporte: R$ 150,00
```

## Testes

São 11 testes automáticos. Eles conferem se categorias e gastos são salvos e listados corretamente, se o total por categoria bate, se a conversão de valores está certa e se entradas inválidas são recusadas, como uma categoria repetida ou o valor `25,50,99`.

Instale o pytest:

```
python -m pip install pytest
```

Rode os testes na pasta do projeto:

```
python -m pytest
```

## O que aprendi

O mais difícil foi juntar tabelas com JOIN e agrupar os gastos com GROUP BY para calcular o total por categoria. São conceitos que continuo praticando.

## Próximos passos

- Remover gastos
- Separar os gastos e calcular os totais por mês