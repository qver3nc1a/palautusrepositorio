class TennisGame:

    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_score = 0
        self.player2_score = 0

    points_to_win = 4
    deuce = 3
    scoring = ("Love", "Fifteen", "Thirty", "Forty")

    def won_point(self, player_name):
        if player_name == "player1":
            self.player1_score += 1
        else:
            self.player2_score += 1

    def tied_score(self):
        if self.player1_score < self.deuce:
            scoring = self.scoring[self.player1_score]
            return f"{scoring}-All"
        return "Deuce"

    def advantage_or_win(self):
        score_difference = self.player1_score - self.player2_score

        if score_difference == 1:
            return "Advantage player1"
        if score_difference == -1:
            return "Advantage player2"
        if score_difference > 0:
            return "Win for player1"

        return "Win for player2"

    def regular_score(self):
        player1_points = self.scoring[self.player1_score]
        player2_points = self.scoring[self.player2_score]
        return f"{player1_points}-{player2_points}"

    def get_score(self):
        score = ""
        temp_score = 0

        if self.player1_score == self.player2_score:
            return self.tied_score()

        if (
            self.player1_score >= self.points_to_win
            or self.player2_score >= self.points_to_win
        ):
            return self.advantage_or_win()
        return self.regular_score()
