def somaVendas(valore: list[float], id: int = 0):

    if id == len(valore):
        return 0

    somaTotal = valore[id]

    return somaTotal + somaVendas(valore, id + 1)


print(somaVendas([50.0, 30.0, 20.0]))
