lista = list(["login", "buscar", "login", "logout", "login"])
carates = dict()

for i in lista:

    carates[i] = carates.get(i, 0) + 1


print(carates)
