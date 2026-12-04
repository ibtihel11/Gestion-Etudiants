class Etudiant:
    def __init__(self, id_etudiant, nom, prenom):
        self.id = id_etudiant
        self.nom = nom
        self.prenom = prenom

    def __str__(self):
        return f"Etudiant {self.id} : {self.prenom} {self.nom}"
    
etudiants = []

def ajouter_etudiant(etudiant):
    etudiants.append(etudiant)

def supprimer_etudiant(id_etudiant):
    etudiants[:] = [e for e in etudiants if e.id != id_etudiant]

def afficher_etudiants():
    for etudiant in etudiants:
        print(etudiant)