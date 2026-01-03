class bird():
    def __init__(self):
        print("bird is ready")
    def who(self):
        print('bird')
    def swim(self):
        print("swim faster")

class penguin(bird):
    def __init__(self):
        super().__init__()
        print("penguin is ready")
    def who(self):
        print('penguin')
    def run(self):
        print("run faster")

b=penguin()

b.who()
b.run()
b.swim()