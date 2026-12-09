"""L1. Regola sul nodo Edge: accetta un tempo trascorso da 0 a 60 secondi inclusi.
Valori negativi indicano un orologio disallineato (timestamp futuro) e vanno rifiutati.
In L2 si definirà la regola di freschezza del motore M01.
"""
def entro_limite(secondi, limite):
    return secondi < limite

if __name__ == "__main__":
    limite = 60
    for ritardo in (-1, 59, 60, 61):
        print(ritardo, "secondi", entro_limite(ritardo, limite))
