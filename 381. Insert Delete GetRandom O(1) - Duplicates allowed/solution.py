class RandomizedCollection:

    def __init__(self):
        self.items = []
        self.positions = {}

    def insert(self, val: int) -> bool:
        indices = self.positions.setdefault(val, [])
        self.items.append((val, len(indices)))
        indices.append(len(self.items) - 1)
        return len(indices) == 1

    def remove(self, val: int) -> bool:
        if val not in self.positions:
            return False
        
        idx = self.positions[val].pop()

        if not self.positions[val]:
            del self.positions[val]
        
        last = self.items.pop()

        if idx < len(self.items):
            self.items[idx] = last
            value, offset = last
            self.positions[value][offset] = idx
        
        return True

    def getRandom(self) -> int:
        return random.choice(self.items)[0]


# Your RandomizedCollection object will be instantiated and called as such:
# obj = RandomizedCollection()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()
