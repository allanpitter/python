# Programa: pdv.py
# Autor: <seu nome>
# e-mail: seuemail@email.com
# Versão: 2.0
# Objetivo: Script que simula um PDV de Mercado

produto = input("Nome do produto:")
preco = float(input("Preco unitário (Ex.9.90):"))
quantidade = int(input("Quantidade:"))

if preco <= 0 or qtd <= 0:
    print("Erro: preço e quantidade devem ser maiores que zero.")
else:
    subtotal = preco * qtd
    if subtotal >= 100:
        # aqui entra o aninhado: dentro do bloco do ">= 100"
        if subtotal >= 200:
            desconto = subtotal * 0.15
        else:
            desconto = subtotal * 0.10
    else:
        desconto = 0.0

    total = subtotal - desconto

    print("\n=== RESUMO ===")
    print("Produto:", produto)
    print("Subtotal: R$", subtotal)
    print("Desconto: R$", desconto)
    print("Total: R$", total)
