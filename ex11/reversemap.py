def reverse_map(n: float) -> tuple:
    # La valeur maximale possible de l'indice
    max_index = 65536 * 65536 - 1

    # Vérifier que n est bien dans l'intervalle [0, 1]
    if not (0 <= n <= 1):
        print("Erreur : La valeur doit être entre 0 et 1 !")
        return None

    # Calculer l'indice à partir de n
    index = int(n * max_index)

    # Décomposer l'indice en x et y 
    # On récupère le modulo pour X et la division entière pour Y
    x = index % 65536
    y = index // 65536

    return (x, y)

def main():
    try:
        n = float(input("Entrez une valeur entre 0 et 1 : "))
        
        result = reverse_map(n)
        if result is not None:
            print(f"Coordonnées pour la valeur {n} : {result}")
    except ValueError:
        print("Erreur : Veuillez entrer un nombre décimal valide !")

if __name__ == "__main__":
    main()
