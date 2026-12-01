def saldo_apos_meses(saldo_inicial: float, taxa_mensal: float, meses: int) -> float:
    if meses < 0:
        raise ValueError("Meses não pode ser negativo.")
    if meses == 0:  # Caso base: 0 meses passados

        return round(saldo_inicial, 2)

    saldo_anterior = saldo_apos_meses(saldo_inicial, taxa_mensal, meses - 1)
    print(meses)

    return round(saldo_anterior * (1 + taxa_mensal), 2)


if __name__ == "__main__":
    print("0 meses:", saldo_apos_meses(1000.0, 0.01, 0))  # Esperado: 1000.0
    print("1 mês:", saldo_apos_meses(1000.0, 0.01, 1))  # Esperado: 1010.0
    print("3 meses:", saldo_apos_meses(1000.0, 0.01, 3))  # Esperado: 1030.3
