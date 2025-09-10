import copy
import random

def bot_check(moves,hand):
    if(len(hand) != 5):
            print("Error: bot doesnt have 5 dice")
            return
    if(moves[-1] == "Challenge"):
            print("Error: last move is Challenge, game should have been over.")
            return

class RandomBot:
    
    name = "randombot"
    
    def calc_move(self,moves:list, hand: list):
        if(len(hand) != 5):
            print("Error: bot doesnt have 5 dice")
            return
        #we assume hand is sorted
        #if no moves are played, pick the smallest number to play
        if(len(moves)==0):
            return [1,hand[0]]
        #challenge only if considering your hand and
        #assuming opponent has 5 instances of the same number
        #opponents bid isnt possible
        if(moves[-1] == "Challenge"):
            print("Error: last move is Challenge, game should have been over.")
            return
        if(hand.count(moves[-1][1])+5 < moves[-1][0]): 
            #maybe here i put <=?
            return "Challenge"
        #otherwise just raise by 1 of the same number
        return [moves[-1][0]+1,moves[-1][1]]
        
class ProbabilityBot:
    
    name = "probabilitybot"
    
    def chance_correct(self, number):
        if number >= 6:
            return 0
        if number <= 0:
            return 1
        r = 1
        r -= (5 ** 5 / (6 ** 5))
        if number == 1:
            return r
        r -= (5 ** 5 / (6 ** 5))
        if number == 2:
            return r
        r -= (10 / 36) * ((5 ** 3) / (6 ** 3))
        if number == 3:
            return r
        r -= (10 / 216) * (25 / 36)
        if number == 4:
            return r
        r -= ((5 / 36) / 36) * (5 / 6)
        return r
        
        
    
    def calc_move(self,moves:list, hand: list):
        if(len(hand) != 5):
            print("Error: bot doesnt have 5 dice")
            return
        #we assume hand is sorted
        #if no moves are played, pick the smallest number to play
        if(len(moves)==0):
            return [1,6]
        #challenge only if considering your hand and
        #assuming opponent has 5 instances of the same number
        #opponents bid isnt possible
        if(moves[-1] == "Challenge"):
            print("Error: last move is Challenge, game should have been over.")
            return
        p_him_false = 1 - self.chance_correct(moves[-1][0] - hand.count(moves[-1][1]))
#        print(p_him_false)
        best_p = p_him_false
        best_bid = [-1, -1]
        current_bid = moves[-1]
        for i in range(6):
            current_bid[1] += 1
            if current_bid[1] == 7:
                current_bid[1] = 1
                current_bid[0] += 1
#            print(current_bid, self.chance_correct(current_bid[0] - hand.count(current_bid[1])))
            if self.chance_correct(current_bid[0] - hand.count(current_bid[1])) > best_p:
                best_bid = current_bid
                best_p = self.chance_correct(current_bid[0] - hand.count(current_bid[1]))
#        print(best_bid)
        if best_bid[0] == -1:
            return "Challenge"
#        print("im playing")
        return best_bid
    
        
        
        

    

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
            self.moves.append(self.p2.calc_move(self.moves,self.hand2))
        else:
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
p1 = RandomBot()
p2 = ProbabilityBot()

hand1 = [1,2,3,4,5]
hand2 = [1,1,1,1,1]

#initializing a game
g = Game(p2,p1,handr2,handr1)

#running a game
g.play_game(loud = 1)

"""


play_random_games(number_of_rounds = 10000, p1 = RandomBot(), p2 = ProbabilityBot(), loud = 0)

        
    





