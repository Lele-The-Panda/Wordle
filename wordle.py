from colorama import init, Fore, Back, Style
init(autoreset=True)
import random
import os
import json

# words
Words = [
    "apple", "angle", "about", "alone", "alarm", "adapt", "admit", "adopt", "after", "again",
    "agent", "agree", "ahead", "allow", "along", "alter", "amaze", "amber", "amend", "among",
    "anger", "angle", "angry", "apart", "apply", "arena", "argue", "arise", "array", "arrow",
    "asset", "audio", "audit", "avoid", "awake", "award", "aware", "badly", "baker", "beach",
    "beard", "beast", "begin", "being", "below", "bench", "billy", "birth", "black", "blade",
    "blame", "blank", "blast", "blend", "block", "blood", "board", "boost", "booth", "bound",
    "brain", "brake", "brand", "brave", "bread", "break", "brick", "bring", "broad", "brown",
    "build", "built", "buyer", "cable", "carry", "catch", "cause", "chain", "chair", "chase",
    "cheap", "check", "chest", "chief", "child", "claim", "class", "clean", "clear", "climb",
    "clock", "close", "cloud", "coach", "color", "count", "court", "cover", "craft", "crash",
    "cream", "crime", "cross", "crowd", "cycle", "daily", "dance", "death", "delay", "depth",
    "digit", "dirty", "doubt", "draft", "drama", "dream", "dress", "drink", "drive", "earth",
    "enemy", "entry", "error", "event", "every", "faith", "fault", "field", "fight", "final",
    "first", "focus", "force", "frame", "fresh", "front", "fruit", "giant", "glass", "grant",
    "grape", "great", "green", "gross", "group", "guide", "happy", "harsh", "heart", "heavy",
    "honor", "horse", "hotel", "house", "human", "ideal", "image", "index", "input", "issue",
    "judge", "juice", "knock", "knife", "label", "large", "laser", "later", "laugh", "layer",
    "learn", "lease", "leave", "legal", "light", "limit", "local", "logic", "lucky", "lunch",
    "magic", "major", "maker", "march", "match", "maybe", "media", "metal", "minor", "model",
    "money", "month", "motor", "mount", "music", "azure", "night", "noise", "north", "novel",
    "nurse", "occur", "ocean", "offer", "often", "order", "other", "owner", "panel", "party",
    "phase", "phone", "photo", "piano", "piece", "pilot", "pitch", "place", "plain", "plane",
    "plant", "plate", "point", "power", "press", "price", "pride", "prime", "print", "prior",
    "prize", "proof", "proud", "queen", "quick", "quiet", "quite", "quote", "reach", "react",
    "ready", "refer", "right", "rival", "river", "rough", "round", "route", "royal", "rural",
    "scale", "scene", "scope", "score", "sense", "serve", "setup", "shade", "shake", "shall",
    "shape", "share", "sharp", "sheet", "shelf", "shift", "shine", "shirt", "shock", "shoot",
    "short", "shown", "sight", "since", "skill", "sleep", "small", "smart", "smile", "smoke",
    "solid", "solve", "sound", "south", "space", "spare", "speak", "speed", "spend", "spine",
    "sport", "staff", "stage", "stand", "start", "state", "steam", "steel", "stick", "still",
    "stock", "stone", "store", "storm", "story", "strip", "study", "stuff", "style", "sugar",
    "super", "sweet", "table", "taste", "teach", "thank", "theme", "there", "thing", "think",
    "third", "throw", "tight", "title", "today", "topic", "total", "touch", "tower", "track",
    "trade", "train", "trend", "trial", "trust", "truth", "under", "union", "unity", "value",
    "video", "visit", "voice", "waste", "watch", "water", "weigh", "wheel", "where", "which",
    "while", "white", "whole", "woman", "world", "worry", "worth", "write", "young"
]

print("""=========================
    ★彡 WORDLE 彡★
=========================""")

STREAK_FILE = "streak.json"

# stats
def load_stats():
    if os.path.exists(STREAK_FILE):
        with open(STREAK_FILE, "r") as f:
            return json.load(f)
    return {"streak": 0, "best": 0, "played": 0, "won": 0}

def save_stats(stats):
    with open(STREAK_FILE, "w") as f:
        json.dump(stats, f)

stats = load_stats()

# hints
def give_hint(answer):
    position = random.randint(0, 4)
    print("\n💡 HINT 💡")
    print(f"Letter {position + 1} is '{answer[position].upper()}'\n")

# picking word
def random_word():
    return random.choice(Words)

# checking correct or wrong
def check_guess(guess, answer):
    result = []
    for i in range(5):
        if guess[i] == answer[i]:
            result.append("correct")
        elif guess[i] in answer:
            result.append("present")
        else:
            result.append("absent")
    return result

# print colour. example, wrong = red, correct letter correct place = green...
def print_result(guess, result):
    output = ""
    for i in range(5):
        letter = guess[i].upper()
        if result[i] == "correct":
            output += Back.GREEN + Fore.BLACK + f" {letter} " + Style.RESET_ALL
        elif result[i] == "present":
            output += Back.YELLOW + Fore.BLACK + f" {letter} " + Style.RESET_ALL
        else:
            output += Back.RED + Fore.BLACK + f" {letter} " + Style.RESET_ALL
    print(output)

# show keyboard plus colours
def print_keyboard(used_letters):
    rows = ["qwertyuiop", "asdfghjkl", "zxcvbnm"]
    print()
    for row in rows:
        print(" ", end="")
        for ch in row:
            status = used_letters.get(ch)
            if status == "correct":
                print(Back.GREEN + Fore.BLACK + ch.upper() + Style.RESET_ALL, end="")
            elif status == "present":
                print(Back.YELLOW + Fore.BLACK + ch.upper() + Style.RESET_ALL, end="")
            elif status == "absent":
                print(Back.RED + Fore.BLACK + ch.upper() + Style.RESET_ALL, end="")
            else:
                print(ch.upper(), end=" ")
        print()
    print()

# playing the game
def play():
    answer = random_word()
    used_letters = {}
    guesses = []

    for attempt in range(1, 7):

        # show past guesses
        print("\nPast guesses:")
        for i, g in enumerate(guesses, 1):
            print(f"{i}: {g.upper()}")
        print()

        # max no. of attempts
        guess = input(f"Guess {attempt}/6: ").strip().lower()

        # check if it is 5 letters long
        if len(guess) != 5 or not guess.isalpha():
            print("Invalid input. Must be five letters only.")
            continue

        guesses.append(guess)

        # checking answer
        result = check_guess(guess, answer)
        for i, code in enumerate(result):
            ch = guess[i]
            current = used_letters.get(ch)
            if current != "correct":
                if code == "correct":
                    used_letters[ch] = "correct"
                elif code == "present" and current != "correct":
                    used_letters[ch] = "present"
                elif code == "absent" and current not in ("correct", "present"):
                    used_letters[ch] = "absent"
        print_result(guess, result)
        print_keyboard(used_letters)

        # hint
        if attempt == 3 and guess != answer:
            want_hint = input("Would you like a hint? *Some hints are useless* (y/n): ").lower()
            if want_hint == "y":
                give_hint(answer)

        # stats
        # if player guess the word
        if guess == answer:
            print("You got it in", attempt, "attempts!")
            stats["won"] += 1
            stats["streak"] += 1
            stats["best"] = max(stats["best"], stats["streak"])
            stats["played"] += 1
            save_stats(stats)
            print(f"  Played: {stats['played']}  Won: {stats['won']}  Streak: {stats['streak']}  Best: {stats['best']}")
            break

    else:
        # if player didn't guess
        print("Out of guesses! The word was:", answer.upper())
        stats["streak"] = 0
        stats["played"] += 1
        save_stats(stats)
        print(f"  Played: {stats['played']}  Won: {stats['won']}  Streak: {stats['streak']}  Best: {stats['best']}")

while True:
    # play again?
    play()
    again = input("Play again? (y/n): ").strip().lower()
    if again != "y":
        print("Thanks for playing!")
        break

