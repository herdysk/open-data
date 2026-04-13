# Exercice 8 : copier le contenu d'un fichier
with open("source.txt", "r", encoding="utf-8") as source:
    contenu = source.read()

with open("copie.txt", "w", encoding="utf-8") as copie:
    copie.write(contenu)

print("Copie terminée : source.txt -> copie.txt")
