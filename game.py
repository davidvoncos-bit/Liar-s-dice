import copy
import random
from bots import *



class Game:
    def __init__(self, p1:  RandomBot, p2: RandomBot, hand1: list,hand2: list, turn:int = 0, moves: list = []):
        self.p1 = p1
        self.p2 = p2
        self.hand1 = hand1
        self.hand2 = hand2
        self.turn = turn
        self.moves = moves.copy()

    def play_nxt_move(self):
        if(self.turn % 2):
            move = self.p2.calc_move(self.moves,self.hand2)
            if(move != "Challenge" and (isinstance(move,list)== False or len(move)!=2)):
                raise ValueError("YOU PLAYED AND INVALID MOVE: {move}")
            if (move != "Challenge" and len(self.moves) > 0):
                cond = ((move[0] > self.moves[-1][0]) or (move[0] == self.moves[-1][0] and move[1] > self.moves[-1][1]))
                if(cond == False):
                    raise ValueError("INVALID MOVE")
            else:
                if(move == "Challenge" and len(self.moves) == 0):
                    raise ValueError("You cant challenge on the first move.")
            self.moves.append(self.p2.calc_move(self.moves,self.hand2))
        else:
            move = self.p1.calc_move(self.moves,self.hand1)
            if(move != "Challenge" and (isinstance(move,list)== False or len(move)!=2)):
                raise ValueError("YOU PLAYED AND INVALID MOVE: {move}")
            if (move != "Challenge" and len(self.moves) > 0):
                cond = ((move[0] > self.moves[-1][0]) or (move[0] == self.moves[-1][0] and move[1] > self.moves[-1][1]))
                if(cond == False):
                    raise ValueError("INVALID MOVE")
            else:
                if(move == "Challenge" and len(self.moves) == 0):
                    raise ValueError("You cant challenge on the first move.")
            self.moves.append(self.p1.calc_move(self.moves,self.hand1))

        self.turn+=1
    
    def is_over(self):
        if(len(self.moves) == 0):
            return False
        if(self.moves[-1] == "Challenge"):
            return True
        return False

    def winner(self):
        if(self.is_over() == False):
            print("Problem veliki.")
            return
        
        #print("Duljina ",len(self.moves))
        if((self.hand1+self.hand2).count(self.moves[-2][1]) < self.moves[-2][0]):
#            print("YOU HAVE LIED", (self.turn-1)%2)
#            print(self.hand1, self.hand2, self.hand1 + self.hand2)
#            print(self.moves)
            return (self.turn-1)%2
        else:
            return self.turn%2

    def play_game(self, loud):
        while(self.is_over() == False):
            if loud: print("Move: ",len(self.moves))
            self.play_nxt_move()
            if loud:
                if (self.turn+1)%2 == 0:
                    print(self.p1.name + " played: ",end='')
                else:
                    print(self.p2.name + " played: ",end='')
                if(self.moves[-1] == "Challenge"):
                    print("Challenge")
                else:
                    print(self.moves[-1][1], " exists ", self.moves[-1][0], " times.")
        if loud:
            if self.winner() == 0:
                print("winner is: " + self.p1.name)
            else:
                print("winner is: " + self.p2.name)


def play_random_games(number_of_rounds = 100, p1 = RandomBot(), p2 = RandomBot(), loud = 0):
    print(p1.name + " goes first:")
    p1wins = 0
    p2wins = 0
    for i in range(number_of_rounds):
        hand1 = [ random.randint(1,6) for _ in range(5)]
        hand2 = [ random.randint(1,6) for _ in range(5)]
        if loud:
            print(p1.name, hand1)
            print(p2.name, hand2)
        g = Game(p1, p2, hand1, hand2)
        g.play_game(loud)
        if(g.winner() == 0):
            p1wins += 1
        else: p2wins += 1
    print(p1.name + " won: ", p1wins, "games, with " + str(100 * p1wins/number_of_rounds) + "%")
    print(p2.name + " won: ", p2wins, "games, with " + str(100 * p2wins/number_of_rounds) + "%")
    
    print()
    print(p2.name + " goes first:")
    p1wins = 0
    p2wins = 0
    for i in range(number_of_rounds):
        hand1 = [ random.randint(1,6) for _ in range(5)]
        hand2 = [ random.randint(1,6) for _ in range(5)]
        if loud:
            print(p2.name, hand2)
            print(p1.name, hand1)
        g = Game(p2, p1, hand2, hand1)
        g.play_game(loud)
        if(g.winner() == 0):
            p2wins += 1
        else: p1wins += 1
    print(p1.name + " won: ", p1wins, "games, with " + str(100 * p1wins/number_of_rounds) + "%")
    print(p2.name + " won: ", p2wins, "games, with " + str(100 * p2wins/number_of_rounds) + "%")



"""

#generating random hand
handr1 = [ random.randint(1,6) for _ in range(5)]
handr2 = [ random.randint(1,6) for _ in range(5)]

#making two random bots       
p1 = ProbaBot()
p2 = ProbabilityBot()

hand1 = [1,2,3,4,5]
hand2 = [1,1,1,1,1]

#initializing a game
g = Game(p2,p1,handr2,handr1)

#running a game
g.play_game(loud = 1)

"""


play_random_games(number_of_rounds = 10000, p1 = ProbabilityBot(), p2 = TrustingBot(), loud = 0)

        
    





