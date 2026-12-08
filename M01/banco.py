"""L1. Il display di prova accetta un ritardo fino a 60 secondi inclusi.
Il tempo di prova è già non negativo. In L2 si definirà la regola del motore.
"""
def entro_limite(secondi, limite):
    return secondi < limite

if __name__ == "__main__":
    limite = 60
    for eta in (59, 60, 61):
        print(eta, "secondi", entro_limite(eta, limite))
