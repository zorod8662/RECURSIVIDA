def contandorcarates(lista: list[str], idx: int = 0, carates: dict[str] | None = None):
    if carates is None:

        carates = {}

    if len(lista) == idx:

        return carates

    carates[lista[idx]] = carates.get(lista[idx], 0) + 1

    return contandorcarates(lista, idx + 1, carates)


print(contandorcarates([]))
print(contandorcarates(["login", "buscar", "login", "logout", "login"]))
print(contandorcarates(["salvar", "salvar"]))
