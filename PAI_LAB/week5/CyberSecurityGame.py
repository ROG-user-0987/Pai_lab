# CASE STUDY (CODE)

class CyberSecurityGame:

    def __init__(self, security_score=5):

        self.security_score = security_score
        self.max_depth = 3

    def is_terminal(self, depth):

        return depth == self.max_depth

    def evaluate(self):

        return self.security_score

    def get_moves(self, player):

        if player == "Attacker":

            return [-2, -1]   
        else:
            return [1, 2]

    def minimax(self, depth, maximizing_player):

        if self.is_terminal(depth):
            return self.evaluate()

        if maximizing_player:

            max_eval = float('-inf')

            for move in self.get_moves("Attacker"):

                self.security_score += move

                eval = self.minimax(depth + 1, False)

                self.security_score -= move

                max_eval = max(max_eval, eval)

            return max_eval

        else:

            min_eval = float('inf')

            for move in self.get_moves("Defender"):

                self.security_score += move

                eval = self.minimax(depth + 1, True)

                self.security_score -= move

                min_eval = min(min_eval, eval)

            return min_eval


game = CyberSecurityGame()

result = game.minimax(0, True)

print("Final Security Score:", result)