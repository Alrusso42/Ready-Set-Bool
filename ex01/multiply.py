import argparse

# Fonction pour multiplier deux nombres naturels
# On réutilise les opérations bit à bit : &, <<, >>
# Cas pratique en multipliant 5 (101) par 3 (011) :
# On initialise result à 0
# Tant que b > 0 :
# Si b (ici 3 soit 011) a comme dernier bit 1 alors on ajoute a à result soit
# result = 101
# En suite on décale a vers la gauche (équivaut à multiplier par 2) donc a devient 1010 (10 en décimal)
# Puis on décale b vers la droite (équivaut à diviser par 2 en ignorant la partie décimale) donc b devient 001 (1 en décimal)
# A la 2ème itération :
# b à toujours son dernier bit à 1 donc on ajoute a (10) à result (5) soit result = 1111 (15 en décimal)
# On décale a vers la gauche donc a devient 10100 (20 en décimal)
# On décale b vers la droite donc b devient 000 (0 en décimal)
# On a donc comme résultat final 15
def multiplier(a: int, b: int) -> int:
    result = 0
    while b > 0:
        if b & 1:
            result = result + a 
            
        a = a << 1 
        
      
        b = b >> 1
    return result

def main():
    # Gestions des arguments de la ligne de commande
    parser = argparse.ArgumentParser(description="Multiplier deux nombres entiers en utilisant des opérations bit à bit.")
    parser.add_argument('a', type=int, help="Le premier nombre à multiplier")
    parser.add_argument('b', type=int, help="Le deuxième nombre à multiplier")
    args = parser.parse_args()

    result = multiplier(args.a, args.b)

    print(f"Multiplication de {args.a} et {args.b} donne : {result}")

if __name__ == "__main__":
    main()
