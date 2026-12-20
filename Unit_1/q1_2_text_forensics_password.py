# Name: Sugandh Vishwakarma
# Roll Number: 11762
# Unit: Unit 1
# Question Number: 1.2 - Text Forensics & Password Policy Auditor


def mask_token(token: str) -> str:
    if "@" in token and "." in token:
        local, domain = token.split("@", 1)
        if len(local) <= 2:
            masked_local = "*" * len(local)
        else:
            masked_local = local[0] + "*" * (len(local) - 2) + local[-1]
        return f"{masked_local}@{domain}"
    digits_only = "".join(ch for ch in token if ch.isdigit())
    if len(digits_only) >= 8:
        return "*" * (len(digits_only) - 4) + digits_only[-4:]
    return token


def analyze_text(paragraph: str):
    words = paragraph.split()
    sentences = [s.strip() for s in paragraph.replace("!", ".").replace("?", ".").split(".") if s.strip()]

    upper = sum(1 for c in paragraph if c.isupper())
    lower = sum(1 for c in paragraph if c.islower())
    digits = sum(1 for c in paragraph if c.isdigit())
    spaces = sum(1 for c in paragraph if c.isspace())
    specials = len(paragraph) - (upper + lower + digits + spaces)

    cleaned_words = [w.strip(".,!?;:\"'()[]{}") for w in words]
    palindromes = [w for w in cleaned_words if len(w) > 1 and w.lower() == w.lower()[::-1]]
    reversed_words = [w[::-1] for w in words]
    masked_preview = " ".join(mask_token(w) for w in words)

    print("\n--- Text Forensics Report ---")
    print(f"Word Count: {len(words)}")
    print(f"Sentence Count: {len(sentences)}")
    print(f"Characters -> Uppercase: {upper}, Lowercase: {lower}, Digits: {digits}, Special: {specials}, Spaces: {spaces}")
    print(f"Palindrome Words: {palindromes}")
    print(f"Reversed Words: {' '.join(reversed_words)}")
    print(f"Masked Preview: {masked_preview}")


def evaluate_password(password: str):
    rules = {
        "Length >= 10": len(password) >= 10,
        "Contains Uppercase & Lowercase": any(c.isupper() for c in password) and any(c.islower() for c in password),
        "Contains Digit": any(c.isdigit() for c in password),
        "Contains Special Symbol": any(not c.isalnum() and not c.isspace() for c in password),
        "No Spaces": not any(c.isspace() for c in password),
    }
    score = sum(rules.values())

    print("\n--- Password Policy Audit ---")
    for rule, passed in rules.items():
        print(f"[{'PASS' if passed else 'FAIL'}] {rule}")
    print(f"Strength Score: {score} / 5")


def main():
    paragraph = input("Enter a multi-word paragraph: ")
    password = input("Enter a candidate password: ")
    analyze_text(paragraph)
    evaluate_password(password)


if __name__ == "__main__":
    main()
