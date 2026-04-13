# Mini-projet : gestionnaire de notes
FICHIER = "notes.txt"

def ajouter_note():
    nom = input("Nom de l'étudiant : ").strip()
    note = input("Note : ").strip()

    try:
        note_float = float(note)
    except ValueError:
        print("La note doit être un nombre.")
        return

    with open(FICHIER, "a", encoding="utf-8") as fichier:
        fichier.write(f"{nom} - {note_float}\n")

    print("Note ajoutée avec succès.")

def lire_notes():
    notes = []
    try:
        with open(FICHIER, "r", encoding="utf-8") as fichier:
            for ligne in fichier:
                parties = ligne.strip().split(" - ")
                if len(parties) == 2:
                    nom, note = parties
                    try:
                        notes.append((nom, float(note)))
                    except ValueError:
                        pass
    except FileNotFoundError:
        pass
    return notes

def afficher_notes():
    notes = lire_notes()
    if not notes:
        print("Aucune note enregistrée.")
        return

    print("\nNotes enregistrées :")
    for nom, note in notes:
        print(f"- {nom} : {note}")

def calculer_moyenne():
    notes = lire_notes()
    if not notes:
        print("Aucune note disponible.")
        return

    moyenne = sum(note for _, note in notes) / len(notes)
    print("Moyenne :", round(moyenne, 2))

def meilleure_note():
    notes = lire_notes()
    if not notes:
        print("Aucune note disponible.")
        return

    nom, note = max(notes, key=lambda element: element[1])
    print(f"Meilleure note : {nom} avec {note}")

while True:
    print("\n=== Gestionnaire de notes ===")
    print("1. Ajouter une note")
    print("2. Afficher les notes")
    print("3. Calculer la moyenne")
    print("4. Afficher la meilleure note")
    print("5. Quitter")

    choix = input("Choix : ").strip()

    if choix == "1":
        ajouter_note()
    elif choix == "2":
        afficher_notes()
    elif choix == "3":
        calculer_moyenne()
    elif choix == "4":
        meilleure_note()
    elif choix == "5":
        print("Fin du programme.")
        break
    else:
        print("Choix invalide.")
