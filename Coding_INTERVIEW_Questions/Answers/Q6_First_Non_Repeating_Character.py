# Q6. Find the First Non-Repeating Character in a String
text = "swiss"

character_counts = {}

for character in text:
    if character in character_counts:
        character_counts[character] += 1
    else:
        character_counts[character] = 1

first_unique = None

for character in text:
    if character_counts[character] == 1:
        first_unique = character
        break

if first_unique is None:
    print("No non-repeating character")
else:
    print("First non-repeating character:", first_unique)
