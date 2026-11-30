from tennis_game import TennisGame


def main():
    game = TennisGame("player1", "player2")

    print(game.get_score())

    winners = ["player1", "player1", "player2", "player1", "player1"]

    for player_name in winners:
        game.won_point(player_name)
        print(game.get_score())


if __name__ == "__main__":
    main()
