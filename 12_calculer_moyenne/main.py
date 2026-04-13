# Exercice 12 : calculer la moyenne à partir d'un fichier
notes = []

with open("notes.txt", "r", encoding="utf-8") as fichier:
    for ligne in fichier:
        parties = ligne.strip().split(" - ")
        if len(parties) == 2:
            nom, note = parties
            notes.append(float(note))

if notes:
    moyenne = sum(notes) / len(notes)
    print("Moyenne de la classe :", round(moyenne, 2))
else:
    print("Aucune note trouvée.")
