import itertools

# Cette fonction génère un tableau contenant tous les sous-ensembles possibles d'un ensemble donné s.
# Par exemple pour l'ensemble 1 et 2, on aura comme possibilité de sous ensemble :
# Un ensemble vide
# Un ensemble contenant seulement 1
# Un ensemble contenant seulement 2
# Un ensemble contenant 1 et 2
def powerset(s):
    result = []
    for r in range(len(s) + 1):
        result.extend(itertools.combinations(s, r))
    return [list(subset) for subset in result]

def main():
    user_input = input("Veuillez entrer un ensemble d'entiers (séparés par des espaces) ou appuyez sur Entrée pour utiliser un ensemble de test automatique : ")

    if user_input.strip() == "":
        s = [1, 2, 3]
        print("Aucun ensemble fourni. Exécution du test automatique avec l'ensemble : ", s)
    else:
        try:
            s = list(map(int, user_input.split()))
        except ValueError:
            print("Erreur: Veuillez entrer uniquement des entiers.")
            return

    result = powerset(s)

    print("Liste des sous ensembles de", s, ":")
    print(result)
if __name__ == "__main__":
    main()
