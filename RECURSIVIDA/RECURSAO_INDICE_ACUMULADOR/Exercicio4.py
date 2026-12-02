def somaCompra(compras: list[float], minimo: float, id: int = 0, totalCompras: float = 0.0):

    if len(compras) == id:

        return totalCompras

    totalCompras = totalCompras + (compras[id] if compras[id] >= minimo else 0)

    return somaCompra(compras, minimo, id + 1, totalCompras)


print(somaCompra([20.0, 50.0, 15.5, 80.0, 49.9], 50))
