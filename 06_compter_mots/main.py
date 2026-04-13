# Exercice 6 : compter les mots d'un fichier
with open("texte.txt", "r", encoding="utf-8") as fichier:
    contenu = fichier.read()

mots = contenu.split()
print("Nombre total de mots :", len(mots))
