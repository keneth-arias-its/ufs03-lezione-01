"""L1. Il display di prova accetta un ritardo fino a 60 secondi inclusi.
I valori di prova sono già non negativi. In L2 si definirà la regola del motore.
"""
def entro_limite(secondi, limite):
    return secondi < limite

if __name__ == "__main__":
    limite = 60
    for ritardo in (59, 60, 61):
        print(ritardo, "secondi", entro_limite(ritardo, limite))
