class HangmanEngine:
    def __init__(self, secret_word: str):
        self.secret_word = secret_word.upper()
        self.guessed_letters = set()
        self.chances_left = 6
        self.status = "playing"

    def guess_letter(self, char: str) -> dict:
        char = char.upper()

        if char in self.guessed_letters:
            feedback = "Already guessed!"

        else:
            self.guessed_letters.add(char)

            if char in self.secret_word:
                feedback = "Correct!"
            else:
                self.chances_left -= 1
                feedback = "Incorrect!"

        clue = " ".join(
            letter if letter in self.guessed_letters else "_"
            for letter in self.secret_word
        )

        if "_" not in clue:
            self.status = "won"
        elif self.chances_left == 0:
            self.status = "lost"

        return {
            "clue": clue,
            "chances_left": self.chances_left,
            "feedback": feedback,
            "status": self.status
        }