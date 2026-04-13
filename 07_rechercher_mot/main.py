# Exercice 7 : rechercher un mot dans un fichier
mot = input("Entrez le mot à rechercher : ").strip().lower()

with open("texte.txt", "r", encoding="utf-8") as fichier:
    contenu = fichier.read().lower()

nombre = contenu.count(mot)
print(f"Le mot '{mot}' apparaît {nombre} fois.")
