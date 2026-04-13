# Exercice 2 : lire un fichier texte
with open("bonjour.txt", "r", encoding="utf-8") as fichier:
    contenu = fichier.read()

print("Contenu du fichier :")
print(contenu)
