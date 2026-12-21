class Exercise:
    def __init__(self, prompt, answer):
        self.prompt = prompt
        self.answer = answer

    def check(self, user_answer):
        return user_answer.strip().lower() == self.answer.strip().lower()

class TranslationExercise(Exercise):
    def describe(self):
        return f"Переведите: {self.prompt}"

class MultipleChoiceExercise(Exercise):
    def __init__(self, prompt, answer, options):
        super().__init__(prompt, answer)
        self.options = options

    def describe(self):
        options = ", ".join(self.options)
        return f"{self.prompt} ({options})"

te = TranslationExercise("cat", "кот")
mc = MultipleChoiceExercise("What is 2+2?", "4", ["3", "4", "5"])
print(te.describe())
print(mc.describe())
