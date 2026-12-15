
from journal import JournalTaches

# Utilisation du gestionnaire de contexte
with JournalTaches("taches_demo.txt") as journal:

    journal.ajouter_tache("Réviser la POO")
    journal.ajouter_tache("Faire le TP 1")
    journal.ajouter_tache("Apprendre le protocole with")

# Le fichier est automatiquement fermé ici

# Vérification du contenu
with open("taches_demo.txt", "r", encoding="utf-8") as f:
    print(f.read())
