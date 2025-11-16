from npi import eval_formula

print(eval_formula("10&"))
# false
print(eval_formula("10|"))
# true
print(eval_formula("11>"))
# true
print(eval_formula("10="))
# false
print(eval_formula("1011||="))
# true