class Personne :
    def __init__(self, nom:str = "", age: int = 0):
        self.nom = nom
        self.age = age



    def Sepresenter(self):
        if self.age != 0 :
            print(f"Bonjour, je m'appelle {self.nom} et j'ai {self.age} ans")
            if personne1.Est_Majeur(): 
                        print("Vous etes Majeur ")
            else:
                print("Vous etes mineur")
        else:
            print(f"Bonjour, je m'appelle {self.nom}")

        
        



    def Est_Majeur(self):
        if self.age == 0 :
            return False
        elif self.age >= 18:
            return True
        else:
            return False



    def demander_nom (self):
        if self.nom == "":
            self.nom = input("Veuillez entrer votre nom: ")




personne1 = Personne()
personne1.demander_nom ()
personne1.Sepresenter()
