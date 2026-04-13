# Exercice 16 : nettoyer un fichier
with open("brut.txt", "r", encoding="utf-8") as source:
    lignes = source.readlines()

lignes_propres = []

for ligne in lignes:
    ligne = ligne.strip()
    if ligne:
        lignes_propres.append(ligne)

with open("propre.txt", "w", encoding="utf-8") as destination:
    for ligne in lignes_propres:
        destination.write(ligne + "\n")

print("Le fichier propre.txt a été généré.")
