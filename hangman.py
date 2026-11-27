#!/usr/bin/env python3
# Made in discord.gg/codeshare · astra-dev.com.tr
"""Terminal Hangman."""
import argparse
import random
import sys

WORDS = {
    "animals": ["elephant", "giraffe", "penguin", "dolphin", "kangaroo", "octopus", "cheetah"],
    "countries": ["turkey", "brazil", "canada", "norway", "japan", "morocco", "portugal"],
    "programming": ["python", "variable", "compiler", "function", "iterator", "recursion", "boolean"],
}

STAGES = [
    "\n\n\n\n\n=========",
    "\n      |\n      |\n      |\n      |\n=========",
    "  +---+\n      |\n      |\n      |\n      |\n=========",
    "  +---+\n  O   |\n      |\n      |\n      |\n=========",
    "  +---+\n  O   |\n  |   |\n      |\n      |\n=========",
    "  +---+\n  O   |\n /|   |\n      |\n      |\n=========",
    "  +---+\n  O   |\n /|\\  |\n      |\n      |\n=========",
    "  +---+\n  O   |\n /|\\  |\n /    |\n      |\n=========",
    "  +---+\n  O   |\n /|\\  |\n / \\  |\n      |\n=========",
]
MAX_MISSES = len(STAGES) - 1


def masked(word, guessed):
    return " ".join(c if c in guessed else "_" for c in word)


def play(word):
    guessed, misses, hint_used = set(), 0, False
    while True:
        print("\n" + STAGES[misses])
        print(f"\n  {masked(word, guessed)}")
        wrong = sorted(g for g in guessed if g not in word)
        print(f"  misses: {' '.join(wrong) or '-'}  ({MAX_MISSES - misses} left)")
        if all(c in guessed for c in word):
            print(f"\nYou win! The word was '{word}'.")
            return True
        if misses >= MAX_MISSES:
            print(f"\nGame over. The word was '{word}'.")
            return False
        g = input("guess a letter (? for hint): ").strip().lower()
        if g == "?":
            if hint_used:
                print("hint already used")
                continue
            hint_used = True
            g = random.choice([c for c in set(word) if c not in guessed])
            print(f"hint: '{g}'")
        if len(g) != 1 or not g.isalpha():
            print("enter a single letter")
            continue
        if g in guessed:
            print("already guessed")
            continue
        guessed.add(g)
        if g not in word:
            misses += 1


def main():
    ap = argparse.ArgumentParser(description="Play Hangman")
    ap.add_argument("--category", "-c", choices=WORDS)
    ap.add_argument("--words", "-w", help="file with one word per line")
    a = ap.parse_args()
    if a.words:
        try:
            pool = [l.strip().lower() for l in open(a.words, encoding="utf-8")
                    if l.strip().isalpha()]
        except OSError as e:
            print(f"error: {e}")
            return 1
    else:
        pool = WORDS[a.category] if a.category else sum(WORDS.values(), [])
    if not pool:
        print("error: word list is empty")
        return 1
    wins = games = 0
    try:
        while True:
            games += 1
            wins += play(random.choice(pool))
            print(f"score: {wins}/{games}")
            if input("play again? [y/N] ").strip().lower() != "y":
                break
    except (KeyboardInterrupt, EOFError):
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
