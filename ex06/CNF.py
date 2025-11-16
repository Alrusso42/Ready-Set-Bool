class Colors:
    RESET = '\033[0m'
    BOLD = '\033[1m'
    
    RED = '\033[31m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m'
    BLUE = '\033[34m'
    MAGENTA = '\033[35m'
    CYAN = '\033[36m'
    WHITE = '\033[37m'
    
    BG_RED = '\033[41m'
    BG_GREEN = '\033[42m'
    BG_YELLOW = '\033[43m'
    BG_BLUE = '\033[44m'

def colorize(text, color):
    return f"{color}{text}{Colors.RESET}"


# Applique la négation sur chacune des variables et inverse les opérateurs & et |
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


def flatten_associative_operators(expression):
    stack = []
    
    for token in expression:
        if token.isalpha() or token == '!':
            if token == '!' and stack:
                var = stack.pop()
                stack.append(var + '!')
            else:
                stack.append(token)
        elif token in '&|':
            if len(stack) >= 2:
                right = stack.pop()
                left = stack.pop()
                
                if token == '|':
                    left_literals = extract_disjunction_literals(left)
                    right_literals = extract_disjunction_literals(right)
                    all_literals = left_literals + right_literals
                    result = ''.join(all_literals) + '|' * (len(all_literals) - 1)
                elif token == '&':
                    left_literals = extract_conjunction_literals(left)
                    right_literals = extract_conjunction_literals(right)
                    all_literals = left_literals + right_literals
                    result = ''.join(all_literals) + '&' * (len(all_literals) - 1)
                
                stack.append(result)
    
    return stack[0] if stack else expression

def extract_disjunction_literals(expr):
    if '|' not in expr:
        return [expr]
    
    literals = []
    i = 0
    while i < len(expr):
        if expr[i].isalpha():
            literal = expr[i]
            if i + 1 < len(expr) and expr[i + 1] == '!':
                literal += '!'
                i += 1
            literals.append(literal)
        i += 1
    
    return literals

def extract_conjunction_literals(expr):
    if '&' not in expr:
        return [expr]
    
    literals = []
    i = 0
    while i < len(expr):
        if expr[i].isalpha():
            literal = expr[i]
            if i + 1 < len(expr) and expr[i + 1] == '!':
                literal += '!'
                i += 1
            literals.append(literal)
        i += 1
    
    return literals

def move_conjunctions_to_end(expression):
    result = ""
    conjunctions = ""
    
    for char in expression:
        if char == '&':
            conjunctions += char
        else:
            result += char
    
    return result + conjunctions

def negation_normal_form(expression):
    return apply_de_morgan_rpn(expression)

def conjunctive_normal_form(expression):
    nnf_result = apply_de_morgan_rpn(expression)
    flattened = flatten_associative_operators(nnf_result)
    cnf_result = move_conjunctions_to_end(flattened)
    
    return cnf_result


def test_cnf_case(input_expr, expected_output):
    result = conjunctive_normal_form(input_expr)
    is_correct = result == expected_output
    
    status_color = Colors.GREEN if is_correct else Colors.RED
    status_text = "OK" if is_correct else "KO"
    
    print(f"{colorize('Input:', Colors.CYAN)} {colorize(input_expr, Colors.YELLOW)}")
    print(f"{colorize('Result:', Colors.CYAN)} {colorize(result, Colors.WHITE)}")
    print(f"{colorize('Expected:', Colors.CYAN)} {colorize(expected_output, Colors.MAGENTA)}")
    print(f"{colorize('Status:', Colors.CYAN)} {colorize(status_text, status_color)}")
    print(f"{colorize('─' * 50, Colors.BLUE)}")
    
    return is_correct

def main():
    title = "CNF Converter - Tests des Spécifications"
    print(f"\n{colorize(title, Colors.BOLD + Colors.CYAN)}")
    print(f"{colorize('=' * len(title), Colors.BLUE)}\n")
    
    test_cases = [
        ("AB&!", "A!B!|"),
        ("AB|!", "A!B!&"), 
        ("AB|C&", "AB|C&"),
        ("AB|C|D|", "ABCD|||"),
        ("AB&C&D&", "ABCD&&&"),
        ("AB&!C!|", "A!B!C!||"),
        ("AB|!C!&", "A!B!C!&&")
    ]
    
    for i, (input_expr, expected) in enumerate(test_cases, 1):
        print(f"{colorize(f'Test {i}:', Colors.BOLD + Colors.WHITE)}")
        test_cnf_case(input_expr, expected)
        print()


if __name__ == "__main__":
    main()