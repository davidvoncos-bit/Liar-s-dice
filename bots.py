#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Sep 11 09:16:57 2025

@author: david
"""

import copy
import random
import math

def bot_check(moves,hand):
    if(len(hand) != 5):
            print("Error: bot doesnt have 5 dice")
            return
    if(moves[-1] == "Challenge"):
            print("Error: last move is Challenge, game should have been over.")
            return

class HumanBot():
    
    name = "you"
    
    def calc_move(self,moves:list, hand: list):
        if(len(hand) != 5):
            print("Error: bot doesnt have 5 dice")
            return
        if(len(moves) != 0 and moves[-1] == "Challenge"):
            print("Error: last move is Challenge, game should have been over.")
            return
        print("👉 Your turn! Enter bid:")
        vrati=list(map(int,input().split()))
        if vrati[0] == -1: return "Challenge"
        return vrati
    

class RandomBot:
    
    name = "Random Bot"
    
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


class Fixed2Bot:
    
    name = "Fixed2 Bot"
    
    def calc_move(self, moves: list, hand: list):
        if len(moves) == 0: return [2, 6]
        bot_check(moves, hand)
        # Always play [2, 6] if it's a valid move
        if len(moves) == 0 or (moves[-1] != "Challenge" and (moves[-1][0] < 2 or (moves[-1][0] == 2 and moves[-1][1] < 6))):
            return [2, 6]
        # Otherwise, challenge
        return "Challenge"



class Fixed3Bot:
    
    name = "Fixed3 Bot"
    
    def calc_move(self, moves: list, hand: list):
        if len(moves) == 0: return [3, 6]
        bot_check(moves, hand)
        # Always play [3, 6] if it's a valid move
        if len(moves) == 0 or (moves[-1] != "Challenge" and (moves[-1][0] < 3 or (moves[-1][0] == 3 and moves[-1][1] < 6))):
            return [3, 6]
        # Otherwise, challenge
        return "Challenge"
    
    
class PlusOneBot:
    
    name = "Plus One Bot"
    
    def calc_move(self, moves: list, hand: list):
        if len(moves) == 0:
            return [1, 1]
        bot_check(moves, hand)
        if moves[-1] == "Challenge":
            print("Error: last move is Challenge, game should have been over.")
            return
        if(hand.count(moves[-1][1])+5 < moves[-1][0]): 
            #maybe here i put <=?
            return "Challenge"
        if moves[-1][1] == 6:
            return [moves[-1][0]+1,1]
        return [moves[-1][0],moves[-1][1] +1]  

class ProbaBot:
    
    name = "Proba Bot"
    
    def calc_move(self, moves: list, hand: list):
        if len(moves) == 0:
            # Start with a safe bid: 1 of the most common value in hand
            most_common = max(set(hand), key=hand.count)
            return [1, most_common]
        bot_check(moves, hand)
        if moves[-1] == "Challenge":
            print("Error: last move is Challenge, game should have been over.")
            return

        quantity, value = moves[-1]
        my_count = hand.count(value)
        unknown_dice = 5  # opponent's dice

        # Calculate probability at least 'quantity' dice show 'value'
        # Binomial probability: sum of probabilities for having enough in unknown dice
        prob = 0.0
        for k in range(max(0, quantity - my_count), unknown_dice + 1):
            comb = math.comb(unknown_dice, k)
            prob += comb * (1/6)**k * (5/6)**(unknown_dice - k)

        if prob < 0.1:
            return "Challenge"
        else:
            return [quantity + 1, value]
        

class FastBot:
    
    name = "Fast Bot"
    
    def calc_move(self, moves: list, hand: list): 
        # Only call bot_check if moves is not empty 
        if moves: 
            bot_check(moves, hand)

        # Define most common strongest dice in hand 
        counts = {v: hand.count(v) for v in set(hand)} 
        max_count = max(counts.values()) 
        most_common_values = [v for v, c in counts.items() if c == max_count] 
        most_common = max(most_common_values) 
        
        # Always play most common +1 if possible 
        if len(moves) == 0 or (moves[-1] != "Challenge" and (moves[-1][0] < max_count + 1 or (moves[-1][0] == max_count + 1 and moves[-1][1] < most_common))): 
            return [max_count + 1, most_common] 
        
        # Otherwise, challenge 
        return "Challenge"

class ProbabilityBot:
    
    name = "Probability Bot"
    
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
        current_bid = [0, 0]
        current_bid[0] = moves[-1][0]
        current_bid[1] = moves[-1][1]
        for i in range(6):
            current_bid[1] += 1
            if current_bid[1] == 7:
                current_bid[1] = 1
                current_bid[0] += 1
#            print(current_bid, self.chance_correct(current_bid[0] - hand.count(current_bid[1])))
            if self.chance_correct(current_bid[0] - hand.count(current_bid[1])) > best_p:
                best_bid[0] = current_bid[0]
                best_bid[1] = current_bid[1]
                best_p = self.chance_correct(current_bid[0] - hand.count(current_bid[1]))
#        print(best_bid, best_p)
        if best_bid[0] == -1:
            return "Challenge"
#        print("im playing")
        return best_bid
    
class TrustingBot:

    name = "Trusting bot"

    def calc_move(self,moves: list,hand: list):
        mx = 1
        for i in hand:
            if(hand.count(i)>= hand.count(mx)):
                mx=i
            
        if(len(moves) == 0):
            return [hand.count(mx),mx]
        
        bot_check(moves,hand)
        #line above doesnt matter
        hand.sort()
        mx = 1
        if(moves[-1][0] == 1):
            for i in hand:
                if(hand.count(i)>= hand.count(mx)):
                    mx=i
            return [max(2,hand.count(mx)),mx]
        #i%2 player makes the ith move (starting from zero)
        to_play = len(moves)%2
        for i in  range(len(moves)-1):
            if(moves[i][0] > 1 and to_play != i%2 and moves[i][1] == moves[-1][1]):
                #if he already bid the same die once, then challenge him
                return "Challenge"
            if(moves[i][0] > 1 and to_play == i%2 and moves[i][1] == moves[-1][1]):
                #if he tries to raise me on the same number, always challenge him
                return "Challenge"

        #we assume theres 50 - 50 chance that opponent bids either their
        #number of dice or number of dice + 1 
        #in the first case, if we have at least one die, we bid +1
        # if not then try smth else or Challenge if its a high number     
        if(random.randint(0,1) == 1):
            if(hand.count(moves[-1][1]) > 0):
                return [hand.count(moves[-1][1]) + moves[-1][0], moves[-1][1]]
            else:
                #this is the case where i think he got it right
                #return [max(hand.count(mx),moves[-1][0]+1),mx]
                return "Challenge"
        
        #we believe he has his bid - 1, now if he have none we challenge
        #he believes we have 1 if theres no previous bids
        if (hand.count(moves[-1][1]) == 0):
            return "Challenge"
        elif (hand.count(moves[-1][1]) == 1):
            #needs a fix
            #we need to do something else, try to bluff
            for i in hand:
                if(hand.count(i) > moves[-1][0] or (hand.count(i) == moves[-1][0] and i>moves[-1][1])):
                    #play it safe
                    return [hand.count(i),i]
            if(mx > moves[-1][1]):
                return [moves[-1][1],mx]
            
            return [moves[-1][0]+1,mx]
            
        else:
            return [moves[-1][0]-1+hand.count(moves[-1][1]),moves[-1][1]]
        
class BluffinBot:

    name = "Bluffing bot"

    def calc_move(self, moves: list,hand: list):
        mn = 1
        hand.sort()
        for i in hand:
            if(hand.count(i) == 0):
                mn = i
        mx = 1
        for i in hand:
            if(hand.count(i)>=hand.count(mx)):
                mx=i

        p = 0.4
        x = random.choices([0,1], weights = [p,1-p])[0]

        if(len(moves) == 0):
            if(x == 0):
                return [2,mn]
            else:
                return [hand.count(mx),mx]
        
        if(moves[-1][0] == 1):
            return [2,mx]

        bot_check(moves,hand)



        
            
            

