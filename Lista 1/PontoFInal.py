def Coloca_ponto(s: str) -> str:
    if len(s) == 0:
        return s
    else:
        sep = '.'
        s = s + sep
        return s

print(Coloca_ponto('casa'))
