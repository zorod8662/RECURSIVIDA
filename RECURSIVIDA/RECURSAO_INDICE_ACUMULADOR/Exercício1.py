def filtroTexto(texto: list[str], id: int = 0, correto: list[str] | None = None):

    if correto is None:
        correto = []

    if id == len(texto):
        return correto

    texto[id] = texto[id].strip()
    if len(texto[id]) <= 5:

        correto.append(texto[id])

    return filtroTexto(texto, id + 1, correto)


print(filtroTexto([]))
print(filtroTexto(["  Ana ", "Gabriel", " Lua", "Fernando"]))
print(filtroTexto(["Marcos", "Beatriz"]))
