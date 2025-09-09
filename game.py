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
            return "Challenge"
        #otherwise just raise by 1 of the same number
        return [moves[-1][0]+1,moves[-1][1]]
        
class TrustingBot:
    def calc_move(self,moves: list,hand: list):
        bot_check(moves,hand)
        #line above doesnt matter
        if(len(moves) == 0):
            return [hand.count(6)+1, 6]
        
        
        

    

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

    def play_game(self):
        while(self.is_over() == False):
            print("Na potezu: ",len(self.moves))
            self.play_nxt_move()
            print("Player: ",(self.turn+1)%2," played: ",end='')
            if(self.moves[-1] == "Challenge"):
                print("Challenge")
            else:
                print(self.moves[-1][1], " exists ", self.moves[-1][0], " times.")
        print("winner is: ", self.winner())

#generating random hand
hand_r = [ random.randint(1,6) for _ in range(5)]

#making two random bots       
p1 = RandomBot()
p2 = RandomBot()

hand1 = [1,2,3,4,5]
hand2 = [1,1,1,1,1]

#initializing a game
g = Game(p1,p2,hand1,hand2)

#running a game
g.play_game()