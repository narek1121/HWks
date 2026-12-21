class Quiz:
    def __init__(self, questions):
        self.questions = questions

    def grade(self, answers):
        score = 0
        for question, answer in zip(self.questions, answers):
            correct = question[1]
            if answer.strip().lower() == correct.strip().lower():
                score += 1
        return score

q = Quiz([("2 + 2", "4"), ("capital of France", "Paris")])
print(q.grade(["4", "Paris"]))
