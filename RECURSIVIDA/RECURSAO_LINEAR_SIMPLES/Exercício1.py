def cupons(n: int):

    if n < 0:
        raise ValueError(
            "A quantidade inicial de cupons não pode ser negativa.")

    if n == 0:

        return n

    # Cada rodada n vai sé uma valor diferente
    cuponsResgatados = cupons(n - 1)
    print(f"{n} - {cuponsResgatados}")
    return cuponsResgatados + n


print(cupons(-1))
