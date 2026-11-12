# Q28. Check Whether a String Can Be Segmented into Dictionary Words
text = "leetcode"
word_dictionary = ["leet", "code"]

can_break = [False] * (len(text) + 1)
can_break[0] = True

for end in range(1, len(text) + 1):
    for start in range(end):
        if can_break[start] and text[start:end] in word_dictionary:
            can_break[end] = True
            break

print("Can break into words:", can_break[len(text)])
