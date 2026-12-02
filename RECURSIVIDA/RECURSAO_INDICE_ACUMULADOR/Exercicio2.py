def filtroTemperatura(temperaturas: list[float], id: int = 0, temperaturasFiltradas: float = 0.0):

    if id == len(temperaturas):

        return temperaturasFiltradas

    resulta = temperaturasFiltradas + (1 if temperaturas[id] > 30 else 0)

    return filtroTemperatura(temperaturas, id + 1, resulta)


print("Vazia:", filtroTemperatura([]))  # Esperado: 0
print("Mistas:", filtroTemperatura(
    [22.0, 30.0, 31.5, 28.4, 35.0]),)  # Esperado: 2
print("Nenhuma alta:", filtroTemperatura([18.0, 25.5, 29.9]),)
