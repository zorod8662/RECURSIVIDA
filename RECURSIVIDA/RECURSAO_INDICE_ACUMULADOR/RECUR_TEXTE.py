# EXEMPLO DO BUG (não faça em produção com lista mutável padrão)
def tags_com_bug(tags: list[str], idx: int = 0, acumulado: list[str] = []):
    if idx == len(tags):
        return acumulado

    limpa = tags[idx].strip().lower()
    if limpa:
        acumulado.append(limpa)

    return tags_com_bug(tags, idx + 1, acumulado)


# EXEMPLO SEGURO
def tags_seguro(
    tags: list[str], idx: int = 0, acumulado: list[str] | None = None
) -> list[str]:
    if acumulado is None:
        acumulado = []

    if idx == len(tags):
        return acumulado

    limpa = tags[idx].strip().lower()
    if limpa:
        acumulado.append(limpa)

    return tags_seguro(tags, idx + 1, acumulado)


if __name__ == "__main__":
    print("--- Com lista mutável no padrão (bug) ---")
    # Esperado: ['python']
    print("1ª chamada:", tags_com_bug(["  Python "]))
    # Vaza! Sai ['python', 'sql']
    print("2ª chamada:", tags_com_bug(["  SQL "]))
    print("2ª chamada:", tags_com_bug(["  ad "]))

    print("\n--- Com None e criação interna (seguro) ---")
    # Esperado: ['python']
    print("1ª chamada:", tags_seguro(["  Python "]))
    print("2ª chamada:", tags_seguro(["  SQL "]))          # Esperado: ['sql']
