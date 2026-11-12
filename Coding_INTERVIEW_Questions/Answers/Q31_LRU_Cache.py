# Q31. Implement an LRU Cache with O(1) get() and put()
from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.values = OrderedDict()

    def get(self, key):
        if key not in self.values:
            return -1

        self.values.move_to_end(key)
        return self.values[key]

    def put(self, key, value):
        if self.capacity <= 0:
            return

        if key in self.values:
            self.values.move_to_end(key)

        self.values[key] = value
        if len(self.values) > self.capacity:
            self.values.popitem(last=False)


cache = LRUCache(2)
cache.put(1, 1)
cache.put(2, 2)
first_result = cache.get(1)
cache.put(3, 3)
second_result = cache.get(2)

print("Get key 1:", first_result)
print("Get key 2:", second_result)
