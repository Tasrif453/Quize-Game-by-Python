from question_model import Question
from data import question_data
from quiz_brain import QuestionBrain

question_bank = []
for x in question_data:
    question_text = x['text']
    question_answer = x['answer']
    question = Question(question_text, question_answer)
    question_bank.append(question)

quiz = QuestionBrain(question_bank)
while quiz.still_has_question():
    quiz.next_question()