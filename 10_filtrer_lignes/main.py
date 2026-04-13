# Exercice 10 : filtrer les lignes contenant un mot
mot_cle = "Python"

with open("phrases.txt", "r", encoding="utf-8") as source:
    lignes = source.readlines()

with open("resultat.txt", "w", encoding="utf-8") as resultat:
    for ligne in lignes:
        if mot_cle.lower() in ligne.lower():
            resultat.write(ligne)

print("Les lignes contenant 'Python' ont été enregistrées dans resultat.txt")
