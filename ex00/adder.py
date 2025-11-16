import argparse


# Fonction pour additionner deux nombres naturels
# Opérations autorisés : &,|,^,<<,>>,=,==,!=,<,>,>=,<=
# Opérateurs utilisés : &, ^, <<
# Le & fait une comparaison bit à bit pour trouver les retenues donc si les deux bits sont à 1, 
# on a une retenue (1), sinon 0.
# Le ^ fait une addition bit à bit sans retenue, donc il additionne les bits
# Le << décale tous les bits d'un nombre vers la gauche, ce qui équivaut à multiplier par 2.
# Exemple avec 5 + 8 :
# carry = 101 & 1000, on a donc une comparaison entre 1 et 0, donc carry vaut 0
# a = 101 ^ 1000, on additionne bit à bit sans retenue, donc a vaut 1101 (13 en décimal)
# b = carry << 1, soit 0 à qui on décale les bits vers la gauche, donc b vaut toujours 0
# la boucle s'arrête donc, on return a qui vaut bien 13
def adder(a, b):
    while b != 0:
        carry = a & b 
        a = a ^ b 
        b = carry << 1 

    return a


def main():
    # Gestions des arguments de la ligne de commande
    parser = argparse.ArgumentParser(description="Addition de deux nombres naturels sans utiliser l'addition directe.") 
    parser.add_argument("a", type=int, help="Le premier nombre naturel")
    parser.add_argument("b", type=int, help="Le deuxième nombre naturel") 
    args = parser.parse_args()


    result = adder(args.a, args.b)

    print(f"La somme de {args.a} et {args.b} est {result}")

if __name__ == "__main__":
    main()
