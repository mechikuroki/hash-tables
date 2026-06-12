class HashMap:
    def __init__(self, max_items, max_collisions):
        self.hashmap = []
        for i in range(max_items):
            self.hashmap.append([])
            for _ in range(max_collisions):
                self.hashmap[i].append(None)

        self.hashmap = tuple(self.hashmap)
        self.max_items = max_items
        self.max_collisions = max_collisions
    
    def hash(self, key):
         return sum(bytearray(key, 'utf-8')) % self.max_items

    def append(self, key, value):
        hashed = self.hash(key)
        for idx, i in enumerate(self.hashmap[hashed]):
            if i == None:
                self.hashmap[hashed][idx] = (key, value)
                return

        print("Error. Max collisions of index reached.")

    def remove(self, key):
        hashed = self.hash(key)
        for idx, i in enumerate(self.hashmap[hashed]):
            if i[0] == key:
                self.hashmap[hashed][idx] = None
                return

        print("Error. Not found.")


    def find(self, key):
        hashed = self.hash(key)
        for idx, i in enumerate(self.hashmap[hashed]):
            if i[0] == key:
                print(f"Item found at {hashed}, {idx}, value: {i[1]}")
                return

        print("Error. Not found.")

    def display(self):
        print("(")
        for i in self.hashmap:
            print(i)
        print(")")

    def alter(self, key, value):
        hashed = self.hash(key)
        for idx, i in enumerate(self.hashmap[hashed]):
            if i[0] == key:
                self.hashmap[hashed][idx] = (i[0], value)
                return

        print("Error. Not found.")



hashmap = HashMap(10, 5)

hashmap.append("Hola", "papa")
hashmap.append("Chau", "chiqui tapia te odio")
hashmap.append("Compu", "10")
hashmap.append("Ola", "Agua")
hashmap.append("Alo", "Buen dïa")

hashmap.display()

hashmap.remove("Hola")

hashmap.display()

hashmap.find("Compu")

hashmap.alter("Compu", "100")

hashmap.display()
