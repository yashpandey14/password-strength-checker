# Task 6 - Weather-Report
import secrets
import string

AMBIGUOUS = set("Il1O0o|`'\"")
COMMON = {"password", "123456", "12345678", "qwerty", "abc123", "letmein",
          "admin", "welcome", "iloveyou", "password1"}


def score_password(pw):
    score, tips = 0, []
    score += min(len(pw), 16) * 3
    if len(pw) < 8:
        tips.append("Use at least 8 characters (12+ is better).")
    checks = [
        (any(c.islower() for c in pw), "lowercase letters"),
        (any(c.isupper() for c in pw), "uppercase letters"),
        (any(c.isdigit() for c in pw), "numbers"),
        (any(c in string.punctuation for c in pw), "symbols"),
    ]
    for ok, label in checks:
        if ok:
            score += 13                   
        else:
            tips.append(f"Add {label}.")
    if pw.lower() in COMMON:
        score = min(score, 10)
        tips.append("This is a very commonly used password.")
    if pw and len(set(pw)) <= len(pw) // 3:
        score -= 15
        tips.append("Too many repeated characters.")
    score = max(0, min(100, score))
    rating = ("Very Weak" if score < 30 else "Weak" if score < 50 else
              "Medium" if score < 70 else "Strong" if score < 90 else "Very Strong")
    return score, rating, tips


def generate_password(length=16, lower=True, upper=True, digits=True,
                      symbols=True, exclude_ambiguous=False):
    pools = []
    if lower:
        pools.append(string.ascii_lowercase)
    if upper:
        pools.append(string.ascii_uppercase)
    if digits:
        pools.append(string.digits)
    if symbols:
        pools.append("!@#$%^&*()-_=+[]{};:,.<>?/")
    if exclude_ambiguous:
        pools = ["".join(c for c in p if c not in AMBIGUOUS) for p in pools]
    if not pools:
        raise ValueError("Select at least one character type.")
    if length < len(pools):
        raise ValueError(f"Length must be at least {len(pools)}.")
    # guarantee one of each chosen type, fill the rest, then shuffle securely
    chars = [secrets.choice(p) for p in pools]
    all_chars = "".join(pools)
    chars += [secrets.choice(all_chars) for _ in range(length - len(chars))]
    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)


def ask_yes_no(prompt):
    return input(prompt + " [y/n]: ").strip().lower().startswith("y")


def main():
    while True:
        print("\n--- PASSWORD TOOL ---")
        print("1 Check strength  2 Generate password  3 Quit")
        choice = input("Choice: ").strip()
        if choice == "1":
            pw = input("Password to check: ")
            score, rating, tips = score_password(pw)
            print(f"Score: {score}/100 - {rating}")
            for t in tips:
                print("  -", t)
        elif choice == "2":
            try:
                length = int(input("Length (e.g. 16): "))
                pw = generate_password(
                    length,
                    ask_yes_no("Lowercase?"), ask_yes_no("Uppercase?"),
                    ask_yes_no("Numbers?"), ask_yes_no("Symbols?"),
                    ask_yes_no("Exclude confusing characters (l, 1, I, O, 0)?"),
                )
                print("Generated:", pw)
                print("Strength: %d/100 - %s" % score_password(pw)[:2])
            except ValueError as e:
                print("Error:", e)
        elif choice == "3":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
