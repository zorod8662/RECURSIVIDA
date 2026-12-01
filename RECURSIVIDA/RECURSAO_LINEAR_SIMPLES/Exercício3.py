def cimaMeta(valore: list[float], meta: int, id: int = 0):
    if id == len(valore):
        return None

    if True if valore[id] >= meta else False:

        return valore[id]

    return cimaMeta(valore, meta, id + 1)


print(cimaMeta([200, 404, 503], 500))
