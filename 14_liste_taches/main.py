# Exercice 14 : liste de tâches simple
def ajouter_tache():
    tache = input("Nouvelle tâche : ").strip()
    with open("taches.txt", "a", encoding="utf-8") as fichier:
        fichier.write(tache + "\n")
    print("Tâche ajoutée.")

def afficher_taches():
    try:
        with open("taches.txt", "r", encoding="utf-8") as fichier:
            lignes = fichier.readlines()

        if not lignes:
            print("Aucune tâche enregistrée.")
            return

        print("\nListe des tâches :")
        for i, ligne in enumerate(lignes, start=1):
            print(f"{i}. {ligne.strip()}")
    except FileNotFoundError:
        print("Le fichier taches.txt n'existe pas encore.")

while True:
    print("\n1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Quitter")

    choix = input("Choix : ").strip()

    if choix == "1":
        ajouter_tache()
    elif choix == "2":
        afficher_taches()
    elif choix == "3":
        print("Au revoir.")
        break
    else:
        print("Choix invalide.")
