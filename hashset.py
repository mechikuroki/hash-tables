class HashSet:
    def __init__(self, max_items, max_collisions):
        self.hashset = []
        for i in range(max_items):
            self.hashset.append([])
            for _ in range(max_collisions):
                self.hashset[i].append(None)

        self.hashset = tuple(self.hashset)
        self.max_items = max_items
        self.max_collisions = max_collisions
        
    def hash(self, data):
         return sum(bytearray(data, 'utf-8')) % self.max_items

    def append(self, data):
        hashed = self.hash(data)
        for idx, i in enumerate(self.hashset[hashed]):
            if i == None:
                self.hashset[hashed][idx] = data
                return

        print("Error. Max collisions of index reached.")

    def remove(self, data):
        hashed = self.hash(data)
        for idx, i in enumerate(self.hashset[hashed]):
            if i == data:
                self.hashset[hashed][idx] = None
                return

        print("Error. Not found.")


    def find(self, data):
        hashed = self.hash(data)
        for idx, i in enumerate(self.hashset[hashed]):
            if i == data:
                print(f"Item found at {hashed}, {idx}")
                return

        print("Error. Not found.")

    def display(self):
        print("(")
        for i in self.hashset:
            print(i)
        print(")")


hashset = HashSet(10, 5)

hashset.append("Hola")
hashset.append("Chau")
hashset.append("Compu")
hashset.append("Ola")
hashset.append("Alo")

hashset.display()

hashset.remove("Hola")

hashset.display()

hashset.find("Compu")

