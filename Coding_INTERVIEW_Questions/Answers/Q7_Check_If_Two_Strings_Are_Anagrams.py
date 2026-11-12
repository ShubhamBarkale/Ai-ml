# Q7. Check Whether Two Strings Are Anagrams Without sorted()
first_text = "listen"
second_text = "silent"

character_counts = {}

for character in first_text:
    character_counts[character] = character_counts.get(character, 0) + 1

for character in second_text:
    character_counts[character] = character_counts.get(character, 0) - 1

are_anagrams = len(first_text) == len(second_text)

for count in character_counts.values():
    if count != 0:
        are_anagrams = False

print("Are anagrams:", are_anagrams)
