def apply_de_morgan_rpn(expression):
    stack = []
    operators = {'|': '&', '&': '|'}

    for token in expression:
        if token in operators:
            right = stack.pop()
            left = stack.pop()
            stack.append(f"{left}{right}{token}")

        elif token == '!':
            if stack:
                top = stack.pop()
                negated_expression = ''.join(f"{ch}!" if ch.isalpha() else operators[ch] if ch in operators else ch for ch in top)
                stack.append(negated_expression)


        elif token == '>':
            right = stack.pop()
            left = stack.pop()
            stack.append(f"{left}!{right}|")

        elif token == '=':
            right = stack.pop()
            left = stack.pop()
            stack.append(f"{left}{right}&{left}!{right}!&|")

        else:
            stack.append(token)

    return stack[0]

# Fonction pour obtenir la forme normale négative d'une expression
# Principe de  la forme normale de négation :
# Exemple en français :
# On prend cette formule !(A & B) qui signifie "Pas (A et B)"
# La forme normale négative voudrait qu'on dise "Pas A ou Pas B"
# Donc !(A & B) devient !A | !B  
def negation_normal_form(expression):
    return apply_de_morgan_rpn(expression)


def main():
    print(f"{negation_normal_form('AB&!')}")
    print(f"{negation_normal_form('AB|!')}")
    print(f"{negation_normal_form('AB>')}")
    print(f"{negation_normal_form('AB=')}")
    print(f"{negation_normal_form('AB|C&!')}")

if __name__ == "__main__":
    main()
