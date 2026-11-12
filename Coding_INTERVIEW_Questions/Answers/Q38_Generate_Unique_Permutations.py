# Q38. Generate All Permutations of a String Without Duplicates
text = "AAB"

character_counts = {}
for character in text:
    character_counts[character] = character_counts.get(character, 0) + 1

permutations = []


def build_permutations(current_text):
    if len(current_text) == len(text):
        permutations.append(current_text)
        return

    for character in character_counts:
        if character_counts[character] > 0:
            character_counts[character] -= 1
            build_permutations(current_text + character)
            character_counts[character] += 1


build_permutations("")

print("Unique permutations:", permutations)
