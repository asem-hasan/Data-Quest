import random

achievements = [
    "First Blood", "Speed Runner", "Treasure Hunter", "Master Explorer",
    "Dragon Slayer", "Night Owl", "Early Bird", "Puzzle Solver",
    "Perfect Aim", "Survivor", "Team Player", "Lone Wolf",
    "Legendary Warrior", "Master Builder",
    "Fast Learner", "Coin Collector", "Secret Finder", "Boss Hunter",
    "Unstoppable", "Sharp Shooter", "Marathon Runner", "Quick Thinker",
    "Grand Champion", "Master Chef", "World Traveler",
    "Lucky Winner", "Hidden Genius", "Fearless Fighter",
    "Ultimate Collector", "Game Master"
]

achievements_set = set(achievements)


def gen_player_achievements() -> set[str]:
    achievements_set: set[str] = set()
    achievements_num = random.randint(1, 10)
    while len(achievements_set) < achievements_num:
        achievement = random.randint(0, len(achievements) - 1)
        element = achievements[achievement]
        achievements_set.add(element)
    return achievements_set


if __name__ == "__main__":
    print("=== Player Achievement Tracker ===\n")
    alice = gen_player_achievements()
    bob = gen_player_achievements()
    charlie = gen_player_achievements()
    dylan = gen_player_achievements()
    print(f"Player Alice: {alice}")
    print(f"Player Bob: {bob}")
    print(f"Player Charlie: {charlie}")
    print(f"Player Dylan: {dylan}")
    print(f"\nAll distinct achievements: {alice | bob | charlie | dylan}")
    print(f"Common achievements: {alice & bob & charlie & dylan}")
    print(f"Only Alice has: {alice - bob - charlie - dylan}")
    print(f"Only Bob has: {bob - alice - charlie - dylan}")
    print(f"Only Charlie has: {charlie - alice - bob - dylan}")
    print(f"Only Dylan has: {dylan - alice - bob - charlie}")
    print(f"Alice is missing: {achievements_set - alice}")
    print(f"Bob is missing: {achievements_set - bob}")
    print(f"Charlie is missing: {achievements_set - charlie}")
    print(f"Dylan is missing: {achievements_set - dylan}")
