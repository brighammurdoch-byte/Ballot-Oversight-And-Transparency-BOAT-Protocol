class Runner:
    def __init__(self, name, height, mile_time):
        self.name = name
        self.height = height
        self.mile_time = mile_time

    def __str__(self):
        return self.name + " " + str(self.height) + " " + str(self.mile_time)

    def train(self, daysTraining):
        self.mile_time = self.mile_time * (.99 ** (daysTraining/100))

class ProRunner (Runner):
    def __init__(self, name, team, height, mile_time):
        self.name = name
        self.team = team
        self.height = height
        self.mile_time = mile_time

    def __str__(self):
        return self.name + " " + self.team + " " + str(self.height) + " " + str(self.mile_time)

    def train(self, daysTraining):
        self.mile_time = self.mile_time * (.97 ** (daysTraining/100))


runner1 = Runner("Bill", 5.5, 6.3)
runner2 = ProRunner("Jack", "Tigers", 6, 8.5)
bobby = Runner("Bobby", 4.3, 8)
jill = Runner("Jill", 6.1, 7.3)
fast_boy = ProRunner("Uegene", "Bears", 6.3, 7.9)
fast_girl = ProRunner("Angelina", "Chuckers", 5.8, 12.7)

print(runner1)
print(runner2)
runner1.train(200)
runner2.train(5000)
print(runner1)
print(runner2)

team = [runner1, runner2, bobby, jill, fast_boy, fast_girl]

team_time = 0
for i in team:
    i.train
    team_time += i.mile_time
    print (i)

print(team_time)