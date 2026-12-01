def saldo_final(movimentos: list[float], idx: int = 0, saldo: float = 0.0):
    if idx == len(movimentos):  # Caso base: fim do extrato
        return round(saldo, 2)

    novo_saldo = saldo + movimentos[idx]
    return saldo_final(movimentos, idx + 1, novo_saldo)


if __name__ == "__main__":
    print("Sem movimentos:", saldo_final([]))  # Esperado: 0.0
    print(
        "Entradas e saídas:",
        saldo_final([500.0, -120.5, -79.5, 200.0]),
    )  # Esperado: 500.0
