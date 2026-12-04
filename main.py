from etudiant import Etudiant
from note import Note


def afficher_message():
    print("Bienvenue dans la gestion des étudiants")


if __name__ == "__main__":
    afficher_message()
    etudiant = Etudiant(1, "Yengui", "Ibtihel")
    note = Note("DevOps", 16)
    print(etudiant)
    print(note)