from itertools import product

def evaluate_rpn(formula, assignments):
    stack = []
    for char in formula:
        if char.isalpha():
            stack.append(assignments[char])
        elif char == '0':
            stack.append(False)
        elif char == '1':
            stack.append(True)
        elif char == '!':
            if len(stack) < 1:
                return False, "Erreur: Utilisation invalide de l'opérateur '!'"
            val = stack.pop()
            stack.append(not val)
        elif char == '&':
            if len(stack) < 2:
                return False, "Erreur: Utilisation invalide de l'opérateur '&'"
            val2 = stack.pop()
            val1 = stack.pop()
            stack.append(val1 and val2)
        elif char == '|':
            if len(stack) < 2:
                return False, "Erreur: Utilisation invalide de l'opérateur '|'"
            val2 = stack.pop()
            val1 = stack.pop()
            stack.append(val1 or val2)
        elif char == '^':
            if len(stack) < 2:
                return False, "Erreur: Utilisation invalide de l'opérateur '^'"
            val2 = stack.pop()
            val1 = stack.pop()
            stack.append(val1 != val2)
        elif char == '>':
            if len(stack) < 2:
                return False, "Erreur: Utilisation invalide de l'opérateur '>'"
            val2 = stack.pop()
            val1 = stack.pop()
            stack.append(not val1 or val2)
        elif char == '=':
            if len(stack) < 2:
                return False, "Erreur: Utilisation invalide de l'opérateur '='"
            val2 = stack.pop()
            val1 = stack.pop()
            stack.append(val1 == val2)
        else:
            return False, f"Erreur: Caractère invalide dans la formule: {char}"

    if len(stack) != 1:
        return False, f"Erreur: Formule invalide, la pile contient plus d'un élément: {stack}"

    return stack[0], None

# Détermine si une formule RPN est satisfaisable.
# Une formule RPN est satisfaisable s'il existe au moins une assignation des variables qui rend la formule vraie.
# Un peu le même fonctionnement que dans truth.py mais on cherche juste une assignation qui rend la formule vraie soit true.
# On va donc générer toutes les combinaisons possibles des valeurs True/False pour les variables de la formule et si au moins
# une assignation rend la formule vraie, on retourne True.
def sat(formula):
    valid_operators = {'|', '&', '!', '^', '>', '='}
    valid_constants = {'0', '1'}
    valid_chars = set("ABCDEFGHIJKLMNOPQRSTUVWXYZ") | valid_operators | valid_constants

    for char in formula:
        if char not in valid_chars:
            return False, f"Erreur: Caractère invalide dans la formule: {char}"

    variables = set(char for char in formula if char.isalpha())

    if not variables:
        if any(char in {'0', '1'} for char in formula):
            result, error = evaluate_rpn(formula, {})
            if error:
                return False, error
            return result, None
        return False, "Erreur: Aucune variable dans la formule"

    all_assignments = product([False, True], repeat=len(variables))

    for assignment in all_assignments:
        assignments = dict(zip(variables, assignment))
        result, error = evaluate_rpn(formula, assignments)
        if error:
            return False, error
        if result:
            return True, None

    return False, None

def main():
    test_cases = [
        ("AB|", True),
        ("AB&", True),
        ("AA!&", False),
        ("AA^", False)
    ]

    for formula, expected in test_cases:
        result, error = sat(formula)
        if error:
            print(f"False, {error}")
        else:
            print(result)

if __name__ == "__main__":
    main()
