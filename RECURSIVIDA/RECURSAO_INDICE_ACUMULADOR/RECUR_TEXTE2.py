def remover_caracteres(texto: str, proibidos: str, idx: int = 0, resultado: str = ""):
    if idx == len(texto):  # Caso base: fim da string
        return resultado

    atual = texto[idx]
    proximo_resultado = resultado if atual in proibidos else resultado + atual
    return remover_caracteres(texto, proibidos, idx + 1, proximo_resultado)


if __name__ == "__main__":
    print("Telefone formatado:", remover_caracteres(
        "(27) 99999-1234", "()- "),)  # Esperado: '27999991234'

    print("String vazia:", remover_caracteres("", "-."),)  # Esperado: ''

    # Em todos esse código vc consegue peceber que tem uma variavel valendo nanda no final que e onde que e acumulado o resultado
