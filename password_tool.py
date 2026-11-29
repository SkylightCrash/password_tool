import string
import random

def generer(longueur, symboles=True):
    alphabet = string.digits + string.ascii_lowercase + string.ascii_uppercase
    if symboles:
        alphabet += string.punctuation
    password = ""
    for _ in range(longueur):
        password += random.choice(alphabet)
    return password


longueur = int(input("Quelle doit etre la longueur de votre mot de passe ? "))

choix = 0
while choix not in (1, 2):
    try:
        choix = int(input("Type de mot de passe ?\n1: avec symboles\n2: sans symboles\n> "))
    except ValueError:
        print("Entre 1 ou 2, pas du texte.")

if choix == 1:
    password = generer(longueur, symboles=True)
else:
    password = generer(longueur, symboles=False)

print(password)
