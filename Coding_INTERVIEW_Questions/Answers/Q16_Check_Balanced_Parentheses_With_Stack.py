# Q16. Check Whether Parentheses Are Balanced Using a Stack
text = "({[]})"

opening_brackets = "([{"
matching_brackets = {")": "(", "]": "[", "}": "{"}
stack = []
is_balanced = True

for character in text:
    if character in opening_brackets:
        stack.append(character)
    elif character in matching_brackets:
        if not stack or stack.pop() != matching_brackets[character]:
            is_balanced = False
            break

if stack:
    is_balanced = False

print("Balanced:", is_balanced)
