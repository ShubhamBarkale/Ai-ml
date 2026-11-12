# Q12. Find the Longest Substring Without Repeating Characters
text = "abcabcbb"

last_seen = {}
start = 0
longest_substring = ""

for index, character in enumerate(text):
    if character in last_seen and last_seen[character] >= start:
        start = last_seen[character] + 1

    last_seen[character] = index

    if index - start + 1 > len(longest_substring):
        longest_substring = text[start:index + 1]

print("Longest substring:", longest_substring)
