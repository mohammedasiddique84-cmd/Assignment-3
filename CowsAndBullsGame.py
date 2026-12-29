class CowsAndBullsGame:

    def __init__(self, secret: str):
        self.secret = secret
        self.guesses = 0

    def guess(self, attempt: str) -> dict:

        self.guesses += 1

        cows = 0
        bulls = 0

        for i in range(4):

            if attempt[i] == self.secret[i]:
                cows += 1

            elif attempt[i] in self.secret:
                bulls += 1

        return {
            "cows": cows,
            "bulls": bulls,
            "guesses": self.guesses,
            "game_over": cows == 4
        }

game = CowsAndBullsGame("1234")

print(game.guess("1325"))
print(game.guess("5678"))
print(game.guess("1234"))