from itertools import product


# Codes ANSI pour colorer l'affichage de la table de vérité
COLOR_BLUE = "\033[1;34m" 
COLOR_ORANGE = "\033[1;38;5;214m" 
COLOR_GREEN = "\033[1;32m" 
COLOR_RESET = "\033[0m" 

def apply_operator(op, a, b=None):
    """Applique l'opérateur logique sur les valeurs booléennes"""
    if op == '!':
        return not a                # Négation (NOT)
    elif op == '&':
        return a and b              # Conjonction (AND)
    elif op == '|':
        return a or b               # Disjonction (OR)
    elif op == 'ˆ':
        return a != b               # OU exclusif (XOR)
    elif op == '>':
        return not a or b           # Implication matérielle
    elif op == '=':
        return a == b               # Équivalence logique
    else:
        raise ValueError(f"Opérateur inconnu : {op}")

# Fonctionnement d'une table de vérité : 
# La table de vérité liste toutes les combinaisons possibles des valeurs d'entrée (variables)
# et montre le résultat de la formule logique pour chaque combinaison.
# Par exemple prenons la formule RPN AB& :
# Notre table va retourner les combinaisons suivante :
# Une ligne pour A=0, B=0 => Résultat 0 (False & False = False)
# Une ligne pour A=0, B=1 => Résultat 0 (False & True = False)
# Une ligne pour A=1, B=0 => Résultat 0 (True & False = False)
# Une ligne pour A=1, B=1 => Résultat 1 (True & True = True)
def evaluate_rpn(formula, values):
    """Évalue une formule en notation polonaise inverse avec les valeurs données"""
    stack = [] 
    for token in formula:
        if token.isalpha():
            index = ord(token) - ord('A') 
            stack.append(values[index])
        else:
            if token == '!':
                a = stack.pop()
                stack.append(apply_operator(token, a))
            else: 
                b = stack.pop()
                a = stack.pop()
                stack.append(apply_operator(token, a, b))
    return stack[-1] 

def print_truth_table(formula):
    """Génère et affiche la table de vérité complète pour une formule donnée"""
    # Extraire et trier les variables uniques de la formule
    variables = sorted(set(c for c in formula if c.isalpha()))
    n_vars = len(variables)

    # Calculer la largeur des colonnes pour un affichage aligné
    column_width = max(len(var) for var in variables) + 1

    # Créer et afficher l'en-tête de la table (noms des variables + colonne résultat)
    header = " | ".join(f"{COLOR_BLUE}{var:<{column_width}}{COLOR_RESET}" for var in variables) + f" | {COLOR_BLUE}{'=':<{column_width}}{COLOR_RESET} |"
    print(header)
    
    # Afficher la ligne de séparation sous l'en-tête
    separator = " | ".join([f"{COLOR_ORANGE}{'-' * column_width}{COLOR_RESET}" for _ in variables]) + f" | {COLOR_ORANGE}{'-' * column_width}{COLOR_RESET} |"
    print(separator)

    # Générer toutes les combinaisons possibles (2^n_vars lignes)
    for values in product([0, 1], repeat=n_vars):
        # Créer un dictionnaire variable -> valeur (optionnel, pour debug)
        value_map = dict(zip(variables, values))
        
        # Évaluer la formule avec cette combinaison de valeurs
        result = evaluate_rpn(formula, values)

        # Afficher la ligne de la table avec les valeurs et le résultat
        row = " | ".join(f"{COLOR_GREEN}{value:<{column_width}}{COLOR_RESET}" for value in values) + f" | {COLOR_GREEN}{int(result):<{column_width}}{COLOR_RESET} |"
        print(row)

def main():
    # Demander la formule à l'utilisateur
    formula = input("Entrez la formule en RPN : ").strip()
    
    # Générer et afficher sa table de vérité
    print_truth_table(formula)

if __name__ == "__main__":
    main()