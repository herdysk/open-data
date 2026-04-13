# Exercice 1 : écrire dans un fichier texte
with open("bonjour.txt", "w", encoding="utf-8") as fichier:
    fichier.write("Bienvenue au cours de Python\n")

print("Le fichier bonjour.txt a été créé avec succès.")
