# 🔐 Générateur de mots de passe (Python)

Petit outil en ligne de commande qui génère des mots de passe aléatoires, avec ou sans caractères spéciaux et de la longueur de ton choix.

> Projet réalisé pendant ma première année de bachelor cybersécurité, pour apprendre les bases de Python (fonctions, boucles, gestion des erreurs) et comprendre ce qui rend un mot de passe sûr.

---

## Fonctionnalités

- Longueur au choix
- Deux modes : avec ou sans symboles
- Tirage dans un alphabet unique : chaque caractère a la même probabilité
- Saisies protégées : si on tape du texte à la place d'un nombre, le programme redemande au lieu de planter

## Prérequis

- Python 3.8 ou plus (aucune bibliothèque externe, uniquement la bibliothèque standard)

```bash
python3 --version
```

## Installation et utilisation

```bash
git clone https://github.com/TON-PSEUDO/password-generator.git
cd password-generator
python3 main.py
```

Exemple d'exécution :

```
Quelle doit etre la longueur de votre mot de passe ? 16
Type de mot de passe ?
1: avec symboles
2: sans symboles
> 1
k#9Tq!vL2@xRz7Wb
```

*(Remplace par une vraie exécution de ton programme, ou une capture d'écran.)*

## Comment ça marche

1. Le programme construit un **alphabet** en concaténant les constantes du module `string` :
   `digits`, `ascii_lowercase`, `ascii_uppercase`, et `punctuation` si les symboles sont activés.
2. Il tire un caractère au hasard dans cet alphabet, autant de fois que la longueur demandée.
3. Il assemble les caractères et renvoie le mot de passe.

La fonction principale :

```python
generer(longueur, symboles=True)
```

Elle **renvoie** le mot de passe (sans l'afficher), ce qui permet de la réutiliser et de la tester.

## Choix techniques

### Un alphabet unique, pour des probabilités égales

Ma première version tirait d'abord un *type* de caractères, puis un caractère dans ce type. Les types n'ont pas la même taille (10 chiffres contre 32 symboles) : un chiffre sortait donc bien plus souvent qu'un symbole. En fusionnant tout dans **un seul alphabet**, chaque caractère a la même chance de sortir.

### `secrets` plutôt que `random`

Le module `random` est un générateur **pseudo-aléatoire** : à partir d'une graine, il produit toujours la même suite. Avec `random.seed(42)`, on obtient des résultats identiques à chaque exécution, et un attaquant qui observe assez de sorties peut prédire les suivantes. Le module `secrets` s'appuie sur le générateur aléatoire du système d'exploitation, conçu pour la cryptographie : c'est le bon choix pour un mot de passe.

Démonstration :

```python
import random
random.seed(42)
print(random.randint(0, 100))   # toujours le même résultat
```

> *(À adapter : si ton code utilise encore `random`, dis-le clairement ici et explique que le passage à `secrets` est prévu. Sinon, remplace `random` par `secrets` dans ton code avant de publier.)*

### Gestion des erreurs

`int(input(...))` déclenche une `ValueError` si l'utilisateur tape du texte. Le programme l'attrape avec `try/except` et redemande tant que la saisie n'est pas valide.

## Sécurité

- Le mot de passe n'est ni écrit dans un fichier, ni envoyé sur le réseau.
- Aucune dépendance externe.

## Ce que j'ai appris

- Écrire des fonctions avec paramètres, valeurs par défaut et `return`
- Différence entre `print` (afficher) et `return` (renvoyer une valeur)
- Boucles `for` et `while`, gestion des erreurs avec `try/except`
- Repérer un biais statistique dans un tirage aléatoire
- Différence entre aléatoire prévisible et aléatoire cryptographique

## Pistes d'amélioration

- [ ] Remplacer `random` par `secrets`
- [ ] Fonction `demander_entier()` pour protéger aussi la saisie de la longueur
- [ ] Options supplémentaires (sans majuscules, sans chiffres, sans caractères ambigus)
- [ ] Testeur de robustesse (entropie, liste de mots de passe courants)
- [ ] Arguments en ligne de commande avec `argparse`
- [ ] Tests automatisés avec `pytest`

## Structure du projet

```
password-generator/
├── main.py
├── LICENSE
└── README.md
```

## Licence

Distribué sous licence MIT. Voir le fichier `LICENSE`.

## Avertissement

Projet éducatif. Pour des mots de passe importants, utilise un gestionnaire de mots de passe reconnu (Bitwarden, KeePassXC…).
