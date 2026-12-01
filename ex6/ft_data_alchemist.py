import random

if __name__ == "__main__":
    players = [
        "Alice", "bob", "Charlie", "dylan",
        "Emma", "Gregory", "john", "kevin", "Liam"
    ]
    print("=== Game Data Alchemist ===\n")
    print(f"Initial list of players: {players}")
    players_with_capitalized_names = [name.capitalize() for name in players]
    players_is_capitalized_names = [
      name for name in players
      if name == name.capitalize()
    ]
    print("New list with all names capitalized:", end=" ")
    print(players_with_capitalized_names)
    print("New list of capitalized names only:", end=" ")
    print(players_is_capitalized_names)
    score_dict = {name: random.randint(0, 1000) for name in players}
    print(f"Score dict:: {score_dict}")
    avg = sum(score_dict.values()) / len(score_dict)
    print(f"Score average is {round(avg, 2)}")
    high_scorers = {
      name: score_dict[name] for name in score_dict
      if score_dict[name] > avg
    }
    print(f"High scorers: {high_scorers}")
