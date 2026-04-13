# Exercice 15 : répertoire téléphonique simple
def ajouter_contact():
    nom = input("Nom : ").strip()
    numero = input("Numéro : ").strip()
    with open("contacts.txt", "a", encoding="utf-8") as fichier:
        fichier.write(f"{nom},{numero}\n")
    print("Contact enregistré.")

def afficher_contacts():
    try:
        with open("contacts.txt", "r", encoding="utf-8") as fichier:
            lignes = fichier.readlines()

        if not lignes:
            print("Aucun contact trouvé.")
            return

        print("\nContacts enregistrés :")
        for ligne in lignes:
            nom, numero = ligne.strip().split(",", 1)
            print(f"- {nom} : {numero}")
    except FileNotFoundError:
        print("Le fichier contacts.txt n'existe pas encore.")

while True:
    print("\n1. Ajouter un contact")
    print("2. Afficher les contacts")
    print("3. Quitter")

    choix = input("Choix : ").strip()

    if choix == "1":
        ajouter_contact()
    elif choix == "2":
        afficher_contacts()
    elif choix == "3":
        break
    else:
        print("Choix invalide.")
