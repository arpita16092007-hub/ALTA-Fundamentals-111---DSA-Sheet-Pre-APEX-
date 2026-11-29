def count_characters(s: str) -> None:
    vowels = 0
    consonants = 0
    digits = 0
    spaces = 0
    vowel_set = set("aeiouAEIOU")

    for ch in s:
        if ch in vowel_set:
            vowels += 1
        elif ch.isalpha():
            consonants += 1
        elif ch.isdigit():
            digits += 1
        elif ch == " ":
            spaces += 1

    print(f"Vowels={vowels} Consonants={consonants} Digits={digits} Spaces={spaces}")

# Example usage
count_characters("geeks for geeks121")
