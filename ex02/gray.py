import sys

# Fonction pour convertir un nombre en Gray Code
# Le gray code est une version binaire d'un nombre qui ne bouge qu'un seul bit
# Exemple binaire :
# 7 = 0111
# 8 = 1000
# En passant de 7 à 8 on a modifié les 3 derniers bits
# En Gray Code :
# 7 = 100
# 8 = 1100
# En passant de 7 à 8 on ne modifie qu'un seul bit
# Détail de l'opération : 
# Prenons 7 en binaire il vaut 0111
# On applique l'opération entre parenthèse n >> 1 soit 0111 >> 1 = 0011
# On fait ensuite un XOR entre n et (n >> 1) soit 0111 ^ 0011 = 0100
def gray_code(n: int) -> int:
    return n ^ (n >> 1)

# Fonction main pour tester la conversion
def main():
    if len(sys.argv) != 2:
        print("Usage: python gray_code.py <number>")
        return

    try:
        n = int(sys.argv[1])
    except ValueError:
        print("Veuillez entrer un nombre entier valide.")
        return

    gray = gray_code(n)

    print(f"Gray Code de {n} : {gray} (en binaire : {bin(gray)[2:]})")

if __name__ == "__main__":
    main()
