# def questionnaire(question, rep1, rep2, rep3, rep4, bonne_rep):
#     print("Question: ", question)
#     print("reponse 1: ", rep1)
#     print("reponse 2: ", rep2)
#     print("reponse 3: ", rep3)
#     print("reponse 4: ", rep4)
    
#     reponse = input("Votre reponse s'il vous plait : ")
#     if reponse == bonne_rep :
#         print("Bravo, Vous avez trouver")
#     else :
#         print("Navre, C'est faux ") 


# questionnaire("Quelle est la capitale du SENEGAL","Dakar","Saint-Louis", "Tamba", "Matam", "a")


# Version ameliorer (avec un dectionnaire )
def questionnaire (question):
    titre = question[0]
    choix = question[1]
    bonne_rep = question[2]
    print("Question: ",titre)
    parcours = 0
    for i in range (len(choix)):
        print(f"Reponse {parcours + 1} : ",choix[i])
        parcours = parcours + 1
    
    user_choix = input (f"Entrez votre reponse s'il vous plait 1 & {len(choix)} :  ")
    if user_choix.lower() == bonne_rep.lower():
        print("FELICITATION : vous avez trouve la bonne reponse !")
    else :
        print("NAVRE: vous etes passe a cote !")
        
        
question1 = ("Quelle est la capitale du SENEGAL", ("Dakar","Saint-Louis", "Tamba","Louga", "Matam"),"Dakar")

questionnaire(question1)