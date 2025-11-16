import sys

# Fonction pour évaluer une formule logique en notation polonaise inversée (NPI)
# Procédé : 
# On utilise une pile pour stocker les valeurs booléennes
# Exemple avec la formule "101|&" :
# On lit le premier caractère '1', on l'empile (True)
# On lit le deuxième caractère '0', on l'empile (False)
# On lit le troisième caractère '1', on l'empile (True)
# On a donc comme pile [True, False, True]
# On lit le quatrième caractère '|', on dépile les deux derniers éléments (True et False)
# L'opérateur '|' fait un OU logique entre les deux valeurs dépilées (True | False = True)
# On lit le cinquième caractère '&', on dépile les deux derniers éléments (True et True)
# L'opérateur '&' fait un ET logique entre les deux valeurs dépilées (True & True = True)
# Le résultat final est True
def eval_formula(formula: str) -> bool:
    stack = []
    
    for c in formula:
        if c == '0':
            stack.append(False)
        elif c == '1':
            stack.append(True)
        elif c == '!':
            if stack:
                top = stack.pop()
                stack.append(not top)
        elif c == '&':
            if len(stack) >= 2:
                b = stack.pop()
                a = stack.pop()
                stack.append(a and b)
        elif c == '|':
            if len(stack) >= 2:
                b = stack.pop()
                a = stack.pop()
                stack.append(a or b)
        elif c == 'ˆ':
            if len(stack) >= 2:
                b = stack.pop()
                a = stack.pop()
                stack.append(a != b)
        elif c == '>':
            if len(stack) >= 2:
                b = stack.pop()
                a = stack.pop()
                stack.append((not a) or b)
        elif c == '=':
            if len(stack) >= 2:
                b = stack.pop()
                a = stack.pop()
                stack.append(a == b)
        else:
            print(f"Erreur : caractère invalide '{c}'")
            return False
    
    return stack.pop() if stack else False

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage : python script.py <formula>")
        sys.exit(1)

    formula = sys.argv[1]

    result = eval_formula(formula)
    print(f"Résultat de l'évaluation : {result}")
