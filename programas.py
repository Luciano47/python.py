#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
programas.py - Coleção de mini-programas em Python, num menu só.

Programas incluídos:
  1 - Calculadora (soma, subtração, multiplicação e divisão)
  2 - Tabuada
  3 - Média de notas (com situação: aprovado/recuperação/reprovado)
  4 - Conversor de temperatura (Celsius <-> Fahrenheit)
  5 - Par ou ímpar
  6 - Contador de vogais

Uso: python3 programas.py
"""


def ler_numero(mensagem, tipo=float):
    """Lê um número do teclado; se digitar errado, pede de novo."""
    while True:
        try:
            return tipo(input(mensagem))
        except ValueError:
            print("Valor inválido. Digite um número.")


def calculadora():
    a = ler_numero("Primeiro número: ")
    b = ler_numero("Segundo número: ")
    print(f"{a} + {b} = {a + b}")
    print(f"{a} - {b} = {a - b}")
    print(f"{a} x {b} = {a * b}")
    if b != 0:
        print(f"{a} / {b} = {a / b}")
    else:
        print("Divisão por zero não é permitida.")


def tabuada():
    n = ler_numero("Tabuada de qual número? ", int)
    for i in range(1, 11):
        print(f"{n} x {i:2} = {n * i}")


def media_notas():
    notas = []
    for i in range(1, 5):
        notas.append(ler_numero(f"Nota {i}: "))
    media = sum(notas) / len(notas)
    if media >= 7:
        situacao = "APROVADO"
    elif media >= 5:
        situacao = "RECUPERAÇÃO"
    else:
        situacao = "REPROVADO"
    print(f"Média: {media:.1f} -> {situacao}")


def conversor_temperatura():
    escolha = input("Converter de [C]elsius ou [F]ahrenheit? ").strip().upper()
    if escolha == "C":
        c = ler_numero("Temperatura em °C: ")
        print(f"{c} °C = {c * 9 / 5 + 32:.1f} °F")
    elif escolha == "F":
        f = ler_numero("Temperatura em °F: ")
        print(f"{f} °F = {(f - 32) * 5 / 9:.1f} °C")
    else:
        print("Opção inválida. Digite C ou F.")


def par_ou_impar():
    n = ler_numero("Digite um número inteiro: ", int)
    print(f"{n} é {'PAR' if n % 2 == 0 else 'ÍMPAR'}.")


def contador_vogais():
    texto = input("Digite uma frase: ").lower()
    total = sum(texto.count(v) for v in "aeiou")
    print(f"A frase tem {total} vogais.")


OPCOES = {
    "1": ("Calculadora", calculadora),
    "2": ("Tabuada", tabuada),
    "3": ("Média de notas", media_notas),
    "4": ("Conversor de temperatura", conversor_temperatura),
    "5": ("Par ou ímpar", par_ou_impar),
    "6": ("Contador de vogais", contador_vogais),
}


def main():
    while True:
        print("\n=== PROGRAMAS EM PYTHON ===")
        for chave, (nome, _) in OPCOES.items():
            print(f"{chave} - {nome}")
        print("0 - Sair")
        escolha = input("Escolha uma opção: ").strip()
        if escolha == "0":
            print("Até logo!")
            break
        if escolha in OPCOES:
            print(f"\n--- {OPCOES[escolha][0]} ---")
            OPCOES[escolha][1]()
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
