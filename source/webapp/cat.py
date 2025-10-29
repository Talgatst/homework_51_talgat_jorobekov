import random

class Cat:
    CAT_HAPPY = "cat_happy.jpg"
    CAT_HEALTHY = "cat_healthy.jpg"
    CAT_SAD = "cat_sad.jpg"
        
    def __init__(self, name, age=1, fullness=40, happiness=40, sleeping=False):
        self.name = name
        self.age = age
        self.fullness = fullness
        self.happiness = happiness
        self.sleeping = sleeping

    def change_stat(self, fullness_change=0, happiness_change=0):
        self.fullness += fullness_change
        self.happiness += happiness_change
        if self.fullness > 100:
            self.fullness -= 30
        self.fullness = min(max(self.fullness, 0), 100)
        self.happiness = min(max(self.happiness, 0), 100)

    def feed(self):
        if self.sleeping:
            return
        self.change_stat(fullness_change=15, happiness_change=5)

    def play(self):
        if self.sleeping:
            self.sleeping = False
            self.change_stat(happiness_change=-5)
        else:
            if random.randint(1, 3) == 1:
                self.happiness = 0
            else:
                self.change_stat(fullness_change=-10, happiness_change=15)

    def sleep(self):
        self.sleeping = True

    def get_avatar(self):
        if self.happiness >= 70:
            return self.CAT_HAPPY
        elif self.happiness >= 40:
            return self.CAT_HEALTHY
        else:
            return self.CAT_SAD

    def to_dict(self):
        return {
            'name': self.name,
            'age': self.age,
            'fullness': self.fullness,
            'happiness': self.happiness,
            'sleeping': self.sleeping
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            name=data['name'],
            age=data['age'],
            fullness=data['fullness'],
            happiness=data['happiness'],
            sleeping=data.get('sleeping', False)
        )