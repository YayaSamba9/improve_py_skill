class Question :
    def __init__(self, title:str , choice: (str), good_answer: str):
        self.title = title
        self.choice = choice
        self.good_answer = good_answer
    
    def ask_question(self):
        print("QUESTION: " + self.title)
        for i in range (len(self.choice)):
            print(" ",i + 1,"---", self.choice[i])
        print()
        result_good_answer = False
        ans_int = self.ask_int_answer_for_user(1, len(self.choice))
        if self.choice[ans_int-1].lower() == self.good_answer.lower():
            print("CONGRATULATION: you find the good answer")
            result_good_answer = True
        else:
            print("UNFORTUNATELY: You answer is incorrect")
        return result_good_answer
    
    
    def ask_int_answer_for_user(self,min, max):
        answer_str = input(f"Your Answer please {min} and {max}:")  
        try:
            answer_int = int(answer_str)
            if min <= answer_int <= max:
                return answer_int
            print(f"The answer should be btw {min} and {max}")
        except:
            print("ERROR: You should enter a integer number")
        return self.ask_int_answer_for_user(min, max)
        
        
        


# Questionnare([
#     Question(
#         "What is the capital of France?", ("Marseille", "Nice", "Paris", "Nantes", "Lille"),"Paris"
#     ),
#     Question(
#         "What is the capital of Italy?", ("Rome", "Venice", "Pisa", "Florence"), "Rome"
#     ),
#     Question(
#         "What is the capital of Belgium?", ("Antwerp", "Brussels", "Bruges", "Liège"), "Brussels"
#     )
# ]).run()