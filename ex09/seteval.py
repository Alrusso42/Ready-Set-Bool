# Objectif de la fonction : Évaluer des formules en notation polonaise inverse (NPI) appliquées à des ensembles.
# Par exemple définissons les set A et B :
# A = {1, 2, 3}
# B = {1, 5, 9}
# AB& = A ∩ B (intersection)
# On va donc chercher quel sous ensemble sont commun au set A et B, ici le résultat sera {1}
def eval_set(formula, sets):
    stack = []

    for char in formula:
        if char.isalpha():
            index = ord(char) - ord('A')
            if index < 0 or index >= len(sets):
                raise ValueError(f"Référence d'ensemble invalide: {char}")
            stack.append(sets[index])
        elif char == '!':
            set_to_negate = stack.pop()
            all_elements = set(x for s in sets for x in s)
            stack.append(all_elements - set_to_negate)
        elif char == '&':
            set2 = stack.pop()
            set1 = stack.pop()
            stack.append(set1 & set2)
        elif char == '|':
            set2 = stack.pop()
            set1 = stack.pop()
            stack.append(set1 | set2)
        elif char == 'ˆ':
            set2 = stack.pop()
            set1 = stack.pop()
            stack.append(set1 ^ set2)
        elif char == '>':
            set2 = stack.pop()
            set1 = stack.pop()
            stack.append(set1 - set2)
        elif char == '=':
            set2 = stack.pop()
            set1 = stack.pop()
            stack.append(set1 if set1 == set2 else set())
        else:
            raise ValueError(f"Opérateur invalide dans la formule: {char}")

    if len(stack) != 1:
        raise ValueError(f"Formule invalide, la pile contient plus d'un élément: {stack}")

    return list(stack[0])

def main():

    sets1 = [
        {0, 1, 2},
        {0, 3, 4},
    ]
    print("Résultat de 'AB&':", eval_set("AB&", sets1))

    sets2 = [
        {0, 1, 2},
        {3, 4, 5},
    ]
    print("Résultat de 'AB|':", eval_set("AB|", sets2))

    sets3 = [
        {0, 1, 2},
    ]
    print("Résultat de 'A!':", eval_set("A!", sets3))


    sets_input = []
    num_sets = int(input("Combien d'ensembles voulez-vous fournir ? "))

    for i in range(num_sets):
        set_input = input(f"Entrez l'ensemble {i+1} sous forme de liste de nombres séparés par des espaces : ")
        sets_input.append(set(map(int, set_input.split())))

    formula_input = input("Entrez une formule propositionnelle en notation polonaise inverse (NPI) : ")
    try:
        result = eval_set(formula_input, sets_input)
        print("Résultat de votre formule :", result)
    except ValueError as e:
        print(f"Erreur : {e}")

if __name__ == "__main__":
    main()
