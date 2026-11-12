# Q32. Implement a Min Stack with O(1) push(), pop(), top() and getMin()
class MinStack:
    def __init__(self):
        self.values = []
        self.minimum_values = []

    def push(self, value):
        self.values.append(value)
        if not self.minimum_values or value <= self.minimum_values[-1]:
            self.minimum_values.append(value)

    def pop(self):
        if not self.values:
            return None

        value = self.values.pop()
        if value == self.minimum_values[-1]:
            self.minimum_values.pop()
        return value

    def top(self):
        if not self.values:
            return None
        return self.values[-1]

    def get_min(self):
        if not self.minimum_values:
            return None
        return self.minimum_values[-1]


stack = MinStack()
stack.push(-2)
stack.push(0)
stack.push(-3)
minimum = stack.get_min()
stack.pop()
top_value = stack.top()
minimum_after_pop = stack.get_min()

print("Minimum:", minimum)
print("Top after pop:", top_value)
print("Minimum after pop:", minimum_after_pop)
