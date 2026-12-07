from statistics import Statistics
from player_reader import PlayerReader
from matchers import And, HasAtLeast, PlaysIn, All, Not, HasFewerThan, Or, QueryBuilder


def main():
    url = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
    reader = PlayerReader(url)
    stats = Statistics(reader)

    matcher = And(HasAtLeast(5, "goals"), HasAtLeast(20, "assists"), PlaysIn("PHI"))

    for player in stats.matches(matcher):
        print(player)

    print("\ntesti\n")
    query = QueryBuilder()
    matcher = query.one_of(
        query.plays_in("PHI").has_at_least(10, "assists").has_fewer_than(10, "goals"),
        query.plays_in("EDM").has_at_least(50, "points"),
    ).build()
    for player in stats.matches(matcher):
        print(player)


if __name__ == "__main__":
    main()
