# Exercice 5 : compter les lignes d'un fichier
with open("texte.txt", "r", encoding="utf-8") as fichier:
    lignes = fichier.readlines()

print("Nombre total de lignes :", len(lignes))
