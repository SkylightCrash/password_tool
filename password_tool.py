import string    # jeux de caractères tout prêts (chiffres, lettres, symboles) : https://docs.python.org/3/library/string.html
import random    # tirage aléatoire d'un élément dans une séquence : https://docs.python.org/3/library/random.html


def generer(longueur, symboles=True):
    # Génère un mot de passe de `longueur` caractères et le RENVOIE (sans l'afficher),
    # pour pouvoir le réutiliser ou le tester ailleurs.
    # `symboles` est optionnel : True par défaut, False pour exclure les caractères spéciaux.

    # Alphabet de base : chiffres + minuscules + majuscules, fusionnés en une seule chaîne
    alphabet = string.digits + string.ascii_lowercase + string.ascii_uppercase

    if symboles:
        alphabet += string.punctuation    # on ajoute les caractères spéciaux seulement si demandé

    password = ""                         # le mot de passe commence vide et se construit caractère par caractère

    for _ in range(longueur):             # `_` : la variable de boucle ne sert pas, on veut juste répéter `longueur` fois
        password += random.choice(alphabet)    # un seul tirage dans l'alphabet fusionné : chaque caractère a la même probabilité

    return password


# --- Programme principal ---

# Attention : int() plante avec une ValueError si l'utilisateur tape du texte (cette saisie n'est pas encore protégée)
longueur = int(input("Quelle doit etre la longueur de votre mot de passe ? "))

choix = 0                                 # valeur de départ hors (1, 2) pour que la boucle démarre
while choix not in (1, 2):                # on redemande tant que la réponse n'est ni 1 ni 2
    try:
        choix = int(input("Type de mot de passe ?\n1: avec symboles\n2: sans symboles\n> "))
    except ValueError:                    # levée par int() quand le texte n'est pas convertible en entier
        print("Entre 1 ou 2, pas du texte.")

# À ce stade, choix vaut forcément 1 ou 2
if choix == 1:
    password = generer(longueur, symboles=True)
else:
    password = generer(longueur, symboles=False)

print(password)                           # seul endroit où on affiche : la fonction, elle, se contente de renvoyer
