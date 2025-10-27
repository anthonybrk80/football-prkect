class Player:
    def __init__(self, playerName, playerPosition):
        self.playerName = playerName
        self.playerPosition = playerPosition
class NFLTeam:
    def __init__(self, teamName, players):
        self.teamName = teamName
        self.players = players
    def displayTeam(self):
        print("Team Name:", self.teamName)
        print("Players:")
        for p in self.players:
            print(p.playerName, "-", p.playerPosition)


player1 = Player("Joe Montana", "QB")
player2 = Player("Barry Sanders", "RB")
player3 = Player("Jerry Rice", "WR")
player4 = Player("Graham Gano", "K")

playerList = [player1, player2, player3, player4]

team = NFLTeam("Legends", playerList)

team.displayTeam()