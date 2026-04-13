# Exercice 9 : transformer un texte en majuscules
with open("message.txt", "r", encoding="utf-8") as fichier:
    contenu = fichier.read()

with open("message_majuscule.txt", "w", encoding="utf-8") as fichier:
    fichier.write(contenu.upper())

print("Le fichier message_majuscule.txt a été créé.")
