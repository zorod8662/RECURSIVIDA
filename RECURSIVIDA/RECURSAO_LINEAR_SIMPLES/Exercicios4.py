def cimaMeta(valore: list[int], meta: int, id: int = 0):

    if id == len(valore):
        return 0

    metaBatidas = 1 if valore[id] > 100 else 0

    return metaBatidas + cimaMeta(valore, meta, id + 1)


print(cimaMeta([23.5, 96, 200, 150, 100], 100))
