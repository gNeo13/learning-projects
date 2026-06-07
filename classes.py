class Joke:
    def __init__(self, id, setup, punchline):
        self.id = id
        self.setup = setup
        self.punchline = punchline

    def tell(self):
        print(self.setup)
        print(self.punchline)
    
    def is_same(self, other):
        return self.id == other.id


joke1 = Joke(1, "Why did the chicken cross the road?", "To get to the other side.")
joke2 = Joke(2, "What do you call a fish without eyes?", "A fsh.")
joke3 = Joke(3, "Why don't scientists trust atoms?", "Because they make up everything.")

joke1.tell()
joke2.tell()
joke3.tell()

joke1.setup = "Why did the robot cross the road?"
joke1.tell()

joke4 = Joke(1, "Different setup.", "Different punchline.")
print(joke1.is_same(joke4))
print(joke1.is_same(joke2))

class KnockKnockJoke(Joke):
    def tell(self):
        print("KNOCK KNOCK.")
        print("WHO'S THERE?")
        print(self.setup)
        print(self.setup + " WHO?")
        print(self.punchline)


kk = KnockKnockJoke(99, "Cows go", "No, cows go moo.")
kk.tell()

jokes = [
    Joke(1, "Why don't scientists trust atoms?", "Because they make up everything."),
    KnockKnockJoke(2, "Cows go", "No, cows go moo."),
    Joke(3, "What do you call a fish without eyes?", "A fsh.")
]

for j in jokes:
    j.tell()
    print("---")





