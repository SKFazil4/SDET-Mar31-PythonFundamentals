# Q1
# Create a Team class that contains multiple Player objects.
# Implement a method to print all player names
class Player:
    def __init__(self, name):
        self.name = name

class Team:
    def __init__(self, *names):
        self.players = [Player(name) for name in names]

    # Method to print all player names
    def show_players(self):
        for player in self.players:
            print(player.name)

team = Team("shaik", "abdul", "fazil")
team.show_players()

# Q2
# Why would you use composition instead of inheritance in a Car has-a Engine scenario?