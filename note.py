class Note:
    def __init__(self, matiere, valeur):
        self.matiere = matiere
        self.valeur = valeur

    def __str__(self):
        return f"{self.matiere} : {self.valeur}/20"

notes = []

def ajouter_note(note):
    notes.append(note)
    

def afficher_notes():
    for note in notes:
        print(note)
        

def calculer_moyenne():
    if not notes:
        return 0
    return sum(note.valeur for note in notes) / len(notes)