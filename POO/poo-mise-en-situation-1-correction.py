# POO EXERCICE DE MISE EN SITUATION 1
# genre
#   False : Femme
#   True  : Homme
class Personne:
    def __init__(self, nom: str, age: int, genre: bool):
        self.nom = nom   # crée une variable d'instance : nom
        self.age = age
        self.genre = genre
        print("Constructeur personne " + self.nom)





    def SePresenter(self):
        info_user = "Bonjour, je m'appelle " + self.nom + ", j'ai " + str(self.age) + " ans"
        print(info_user)
        
        genre_str = "Masculin" if self.genre else "Feminin"
        print(f"Genre : {genre_str}")
        
        e_op = "" if self.genre else "e"
            
        if self.EstMajeur():
            print("Je suis majeur" + e_op)
        else:
            print("Je suis mineur" + e_op)
        print()
        



    def EstMajeur(self):
        return self.age >= 18



personne1 = Personne("Yahya", 23, True)
personne1.SePresenter()

personne2 = Personne("Adjouma", 22,False)
personne2.SePresenter()