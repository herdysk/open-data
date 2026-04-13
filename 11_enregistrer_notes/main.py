# Exercice 11 : enregistrer des noms et notes dans un fichier
with open("notes.txt", "w", encoding="utf-8") as fichier:
    for i in range(3):
        nom = input(f"Nom de l'étudiant {i + 1} : ").strip()
        note = input(f"Note de {nom} : ").strip()
        fichier.write(f"{nom} - {note}\n")

print("Les notes ont été enregistrées dans notes.txt")
