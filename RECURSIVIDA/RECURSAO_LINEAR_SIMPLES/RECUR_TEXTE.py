def contar_letra(texto: str, alvo: str, idx: int = 0) -> int:
    if idx == len(texto):  # Caso base: chegou ao fim da string
        return 0

    soma_atual = 1 if texto[idx] == alvo else 0

    return soma_atual, contar_letra(texto, alvo, idx + 1)


if __name__ == "__main__":
    print("String vazia:", contar_letra("", "a"))  # Esperado: 0
    print("Sem ocorrência:", contar_letra("pyth", "z"))  # Esperado: 0
    print("Com ocorrências:", contar_letra("banana", "a"))  # Esperado: 3
