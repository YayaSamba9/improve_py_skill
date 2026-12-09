from question import Question
class Questionnare:
    def __init__(self, questions):
        self.questions = questions
        
    def run(self):
        score = 0
        for question in self.questions : 
            if question.ask_question():
                score += 1
        print("Final Score : ", score ,"/", len(self.questions))
        return score
        
        
        
