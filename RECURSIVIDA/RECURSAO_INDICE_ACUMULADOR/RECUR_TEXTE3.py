def maior_pontuacao(
    pontuacoes: list[int], idx: int = 0, maior_ate_agora: int | None = None
) -> int | None:
    if idx == len(pontuacoes):  # Caso base: fim da lista
        return maior_ate_agora

    atual = pontuacoes[idx]
    if maior_ate_agora is None or atual > maior_ate_agora:
        maior_ate_agora = atual

    return maior_pontuacao(pontuacoes, idx + 1, maior_ate_agora)


if __name__ == "__main__":
    print("Lista vazia:", maior_pontuacao([]))  # Esperado: None
    print(
        "Negativos e positivos:",
        maior_pontuacao([-15, 3, -40, -1]),
    )  # Esperado: -1
    print(
        "Várias pontuações:",
        maior_pontuacao([45, 120, 88, 120, 99]),
    )  # Esperado: 120
