# Exercice 4 : lire un fichier ligne par ligne
with open("cours.txt", "r", encoding="utf-8") as fichier:
    for numero, ligne in enumerate(fichier, start=1):
        print(f"Ligne {numero} : {ligne.strip()}")
