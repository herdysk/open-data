# Exercice 13 : journal d'activités
action = input("Entrez une action à enregistrer : ").strip()

with open("journal.txt", "a", encoding="utf-8") as fichier:
    fichier.write(action + "\n")

print("Action enregistrée dans journal.txt")
