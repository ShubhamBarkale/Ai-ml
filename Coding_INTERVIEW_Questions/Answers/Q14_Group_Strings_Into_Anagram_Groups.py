# Q14. Group a List of Strings into Anagram Groups
words = ["eat", "tea", "tan", "ate", "nat", "bat"]

groups_by_key = {}

for word in words:
    key = "".join(sorted(word))
    if key not in groups_by_key:
        groups_by_key[key] = []
    groups_by_key[key].append(word)

groups = list(groups_by_key.values())

print("Anagram groups:", groups)
