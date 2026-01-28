class Etudiant:
    def __init__(self, nom, matricule, notes):
        self.nom = nom
        self.matricule = matricule
        self.notes = notes

    def calculer_moyenne(self):
        somme = 0
        for note in self.notes:
            somme += note
        moyenne = somme / len(self.notes)
        return moyenne

    def afficher_informations(self):
        print("Nom :", self.nom)
        print("Matricule :", self.matricule)
        print("Notes :", self.notes)
        print("Moyenne :", self.calculer_moyenne())
