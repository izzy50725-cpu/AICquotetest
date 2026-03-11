import random

# You can place phrases here
phrases = [
    "We are members of one body",
    "Each of you helped kill her",
    "There are millions and millions of Eva Smiths",
    "But these girls aren't cheap labour",
    "I know I'm to blame",
    "A man has to mind his own business",
    "Unsinkable, absolutely unsinkable",
    "You killed her- and the child she'd have had too",
    "Why shouldn't they try for higher wages?",
    "Girls of that class-",
    "I did nothing I'm ashamed of",
    "Everything is all right now, Shiela",
    "I didn't feel about her as she felt about me",
    "A lively good-looking girl",
    "A port and lemonade",
    "You mustn't try to build up a kind of wall",
    "If you don't come down sharply on these people...",
    "The fact remains that I did what I did",
    "I accept no blame",
    "She was young and pretty and warm-hearted",
    "She'd had a lot to say- far too much",
    "We are members of one body",
    "Each of you helped kill her",
    "Community and all that nonsense",
    "You're beginning to pretend",
    "We are members of one body.",
    "If men will not learn that lesson, they will be taught it in fire and blood and anguish",
    "You mustn’t try to build up a kind of wall between us and that girl.",
    "The fact remains that I did what I did.",
]

# Game settings
ROUNDS = 50 
ATTEMPTS_PER_ROUND = 3
HINT_ALLOWED = True


def load_phrases_from_file(filename):
    """Optional: load phrases from a text file (one phrase per line)."""
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print("Phrase file not found. Using built-in phrases.")
        return phrases


def create_puzzle(phrase):
    """Remove a random word from the phrase."""
    words = phrase.split()
    missing_index = random.randint(0, len(words) - 1)
    missing_word = words[missing_index]
    words[missing_index] = "____"
    return words, missing_word


def play_round(phrase):
    words, missing_word = create_puzzle(phrase)

    print("\nFill in the missing word:")
    print(" ".join(words))

    attempts = ATTEMPTS_PER_ROUND

    while attempts > 0:
        guess = input(f"\nAttempts left ({attempts}). Your guess: ").strip()

        if guess.lower() == missing_word.lower():
            print("✅ Correct!")
            return True

        attempts -= 1

        if attempts > 0:
            print("❌ Incorrect.")

            if HINT_ALLOWED:
                hint = missing_word[0] + "_" * (len(missing_word) - 1)
                print(f"Hint: starts with '{missing_word[0]}' → {hint}")

    print(f"❌ Out of attempts. The missing word was: '{missing_word}'")
    return False


def main():
    print("🎮 Missing Word Challenge")
    print("--------------------------")

    score = 0

    available_phrases = phrases.copy()
    random.shuffle(available_phrases)

    for round_num in range(1, ROUNDS + 1):

        if not available_phrases:
            available_phrases = phrases.copy()
            random.shuffle(available_phrases)

        phrase = available_phrases.pop()

        print(f"\n===== Round {round_num} =====")

        if play_round(phrase):
            score += 1

        print(f"Current Score: {score}/{round_num}")

    print("\n🎉 Game Over")
    print(f"Final Score: {score}/{ROUNDS}")


if __name__ == "__main__":
    main()
