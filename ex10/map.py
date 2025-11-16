# Objectif de la fonction : Mapper des coordonnées (x, y) dans l'intervalle [0, 1]
# On commence d'abord par un index unique pour chaque paire (x, y) en utilisant la formule :
# index = y * 65536 + x
# L'index représente la position linéaire des coordonnées (x, y) dans une grille de 65536 x 65536.
# On divise cet index par la valeur maximale possible (4294967295) pour obtenir une valeur normalisée entre 0 et 1.
def map(x: int, y: int) -> float:
    # La valeur maximale possible pour x et y (65535)
    max_value = 65535

    # Calculer l'indice unique pour les coordonnées (x, y)
    index = y * (max_value + 1) + x

    # La valeur maximale combinée possible (65536 * 65536 - 1)
    max_combined_value = (max_value + 1) ** 2 - 1

    # Normaliser l'indice dans l'intervalle [0, 1]
    result = index / max_combined_value

  
    return result

def main():
    try:
        x = int(input("Entrez la coordonnée x (0-65535) : "))
        y = int(input("Entrez la coordonnée y (0-65535) : "))

        # Vérifier si les coordonnées sont dans l'intervalle valide
        if 0 <= x <= 65535 and 0 <= y <= 65535:
            result = map(x, y)
            print(f"Valeur mappée pour les coordonnées ({x}, {y}) : {result:.10f}")  # 10 décimales
        else:
            print("Erreur : Coordonnées hors limites !")
    except ValueError:
        print("Erreur : Veuillez entrer des nombres entiers valides !")

if __name__ == "__main__":
    main()
