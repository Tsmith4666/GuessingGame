"""
Program: Number Masters - The Ultimate Guessing Challenge
Author: Tracey Smith
Description:
A menu-driven number guessing game with difficulty levels, hints,
scoring, a saved leaderboard, and player statistics.
"""

import json
import random
from pathlib import Path

STATS_FILE = Path(__file__).with_name("number_masters_stats.json")

# Default information is used when the game is played for the first time.
DEFAULT_STATS = {
    "games_played": 0,
    "games_won": 0,
    "total_attempts": 0,
    "best_score": 0,
    "best_attempts": None,
    "leaderboard": []
}


def load_stats():
    """Load saved game statistics, or create a fresh record."""
    try:
        with open(STATS_FILE, "r", encoding="utf-8") as file:
            stats = json.load(file)

        # Add any fields that may be missing from an older save file.
        for key, value in DEFAULT_STATS.items():
            stats.setdefault(key, value.copy() if isinstance(value, list) else value)

        return stats
    except (FileNotFoundError, json.JSONDecodeError):
        return DEFAULT_STATS.copy()


def save_stats(stats):
    """Save statistics so they are available the next time the game runs."""
    with open(STATS_FILE, "w", encoding="utf-8") as file:
        json.dump(stats, file, indent=4)


def show_banner():
    """Display the game's title and personality."""
    print("\n" + "=" * 48)
    print(r"""
 _   _ _   _ __  __ ____  _____ ____    __  __   _    ____ _____ ____ ____  
| \ | | | | |  \/  | __ )| ____|  _ \  |  \/  | / \  / ___|_   _/ ___/ ___| 
|  \| | | | | |\/| |  _ \|  _| | |_) | | |\/| |/ _ \ \___ \ | || |   \___ \ 
| |\  | |_| | |  | | |_) | |___|  _ <  | |  | / ___ \ ___) || || |___ ___) |
|_| \_|\___/|_|  |_|____/|_____|_| \_\ |_|  |_/_/   \_\____/ |_| \____|____/ 
""")
    print("             THE ULTIMATE GUESSING CHALLENGE")
    print("=" * 48)
    print("Can you outsmart the computer? Let's find out!\n")


def show_menu():
    """Display the main game menu."""
    print("\n--------------- MAIN MENU ---------------")
    print("1. Easy Mode       (1-10, 3 attempts)")
    print("2. Medium Mode     (1-50, 5 attempts)")
    print("3. Hard Mode       (1-100, 5 attempts)")
    print("4. View Leaderboard")
    print("5. View My Statistics")
    print("6. Exit")
    print("-----------------------------------------")
    return input("Choose an option (1-6): ").strip()


def show_leaderboard(stats):
    """Display the five highest-scoring games."""
    print("\n" + "=" * 42)
    print("             HALL OF FAME")
    print("=" * 42)

    leaderboard = sorted(
        stats["leaderboard"],
        key=lambda entry: entry["score"],
        reverse=True
    )[:5]

    if not leaderboard:
        print("No scores yet. Be the first to make the leaderboard!")
    else:
        for position, entry in enumerate(leaderboard, start=1):
            print(
                f"{position}. {entry['player']} - {entry['score']} points "
                f"({entry['difficulty']}, {entry['attempts']} attempts)"
            )

    print("=" * 42)


def show_statistics(stats):
    """Display the player's saved overall statistics."""
    games_played = stats["games_played"]
    games_won = stats["games_won"]

    if games_played > 0:
        win_percentage = (games_won / games_played) * 100
        average_attempts = stats["total_attempts"] / games_played
    else:
        win_percentage = 0
        average_attempts = 0

    print("\n" + "=" * 42)
    print("             PLAYER STATISTICS")
    print("=" * 42)
    print(f"Games played:       {games_played}")
    print(f"Games won:          {games_won}")
    print(f"Win percentage:     {win_percentage:.1f}%")
    print(f"Average attempts:   {average_attempts:.1f}")
    print(f"Highest score:      {stats['best_score']}")

    if stats["best_attempts"] is not None:
        print(f"Fewest attempts in a win: {stats['best_attempts']}")

    print("=" * 42)


def calculate_score(base_score, attempts):
    """Award more points for winning with fewer guesses."""
    return max(10, base_score - ((attempts - 1) * 20))


def play_game(player_name, max_number, max_attempts, difficulty, base_score, stats):
    """Run one round of the number guessing game."""
    secret_number = random.randint(1, max_number)
    attempts = 0
    guesses = []
    won = False

    print("\n" + "-" * 42)
    print(f"       {difficulty.upper()} MODE")
    print("-" * 42)
    print(f"I'm thinking of a number between 1 and {max_number}.")
    print(f"You have {max_attempts} attempts to figure it out.")
    print("Choose wisely. Your score depends on your guesses!")
    print("-" * 42)

    while attempts < max_attempts:
        try:
            guess = int(input(f"\nAttempt {attempts + 1}/{max_attempts} - Your guess: "))
        except ValueError:
            print("That isn't a valid number. Give it another shot!")
            continue

        if guess < 1 or guess > max_number:
            print(f"Stay in the game! Enter a number from 1 to {max_number}.")
            continue

        if guess in guesses:
            print("You already tried that number. Pick a different one!")
            continue

        guesses.append(guess)
        attempts += 1

        if guess == secret_number:
            won = True
            score = calculate_score(base_score, attempts)
            print("\n*** JACKPOT! YOU CRACKED THE CODE! ***")
            print(f"Congratulations, {player_name}!")
            print(f"You found the number in {attempts} attempts.")
            print(f"YOUR SCORE: {score} points")
            break

        difference = abs(secret_number - guess)

        if guess < secret_number:
            print("Too low! Try a higher number.")
        else:
            print("Too high! Try a lower number.")

        if difference <= 5:
            print("You're getting WARM! So close!")
        elif difference >= max(10, max_number // 4):
            print("You're COLD! That guess is pretty far away.")

        if attempts < max_attempts:
            print(f"Attempts remaining: {max_attempts - attempts}")

    if not won:
        score = 0
        print("\nGAME OVER! The computer wins this round.")
        print(f"The secret number was {secret_number}.")
        print("Don't give up. Champions keep practicing!")

    print(f"\nYour guesses: {guesses}")

    # Update and save the player's overall statistics.
    stats["games_played"] += 1
    stats["total_attempts"] += attempts

    if won:
        stats["games_won"] += 1
        stats["best_score"] = max(stats["best_score"], score)

        if stats["best_attempts"] is None:
            stats["best_attempts"] = attempts
        else:
            stats["best_attempts"] = min(stats["best_attempts"], attempts)

        stats["leaderboard"].append({
            "player": player_name,
            "score": score,
            "difficulty": difficulty,
            "attempts": attempts
        })
        stats["leaderboard"] = sorted(
            stats["leaderboard"],
            key=lambda entry: entry["score"],
            reverse=True
        )[:10]

    save_stats(stats)
    print("Your game statistics have been saved!")


def main():
    """Start the game and handle the main menu."""
    stats = load_stats()
    show_banner()

    player_name = input("Enter your player name: ").strip()
    if not player_name:
        player_name = "Player"

    print(f"\nWelcome, {player_name}! Your challenge starts now.")

    while True:
        choice = show_menu()

        if choice == "1":
            play_game(player_name, 10, 3, "Easy", 100, stats)
        elif choice == "2":
            play_game(player_name, 50, 5, "Medium", 200, stats)
        elif choice == "3":
            play_game(player_name, 100, 5, "Hard", 300, stats)
        elif choice == "4":
            show_leaderboard(stats)
        elif choice == "5":
            show_statistics(stats)
        elif choice == "6":
            print(f"\nThanks for playing, {player_name}!")
            print("Keep practicing, and come back to defend your high score!")
            print("NUMBER MASTERS signing off. See you next time!")
            break
        else:
            print("Invalid menu choice. Please select a number from 1 to 6.")


if __name__ == "__main__":
    main()
