#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Sep 11 09:16:57 2025

@author: david
"""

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
    
        