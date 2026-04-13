# Exercice 3 : ajouter du texte à la fin d'un fichier
with open("bonjour.txt", "a", encoding="utf-8") as fichier:
    fichier.write("Nous apprenons la manipulation des fichiers.\n")

print("Texte ajouté avec succès.")
