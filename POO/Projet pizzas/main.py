class Pizza :
    def __init__(self, nom, prix, ingredients, veget ) :
        self.nom = nom
        self.prix = prix
        self.ingredients = ingredients
        self.vegetarienne = veget

    def affiche_info(self):
        print(f"PIZZA: {self.nom}: {self.prix}€" )
        print(", ".join(self.ingredients))
        # veg_str = ""
        # if self.vegetarienne:
        #     veg_str = " - VEGETARIENNE"            
        #     print(f"PIZZA: {self.nom}: {self.prix}€" + veg_str)
        #     print(", ".join(self.ingredients))
        
    




pizzas = (Pizza("Norgienne", 8.0, ("GGG", "Jambon"), False) ,
          Pizza("Vegetarienne ", 12.2, ("Tomate", "Ardo"), True) 
          )
for pizza in pizzas:
    # if "Tomate" in pizza.ingredients:
    # if pizza.prix <= 10.0:
    pizza.affiche_info()
    print("--------------------------------------------------------")