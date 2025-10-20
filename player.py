
import sys
from gametext import *

class Player:
    def __init__(self, state, time, potions, rooms, dextrous,place,trueending, atkbuff):
        self.state = state
        self.time = time
        self.potions = potions
        self.rooms = rooms
        self.dextrous = dextrous # this particular variable is used to decide whether the protagonist can hold potions or not
        self.place = place #3 places: puzzleroom, monsterroom and bossroom
        self.trueending =trueending
        self.atkbuff=atkbuff

    def printstate(self):
        if self.rooms==1:
            print ("Ooh, you've just discovered something.")
            print ("This dungeon has a MENU FUNCTION?")
        print ("Time left:",self.time)
        if self.state ==0: #human
            print(transformlist[0])
        if self.state ==1: #ears
            print(transformlist[1])
        if self.state ==2: #fur 1
            print(transformlist[2])
        if self.state ==3: #fur 2 
            print(transformlist[3])
        if self.state ==4: #feet
            print(transformlist[4])
        if self.state ==5: #tail
            print(transformlist[5])
        if self.state ==6: #paws
            print(transformlist[6])
        if self.state ==7: #muzzle
            print(transformlist[7])
        if self.state ==8: #quad
            print(transformlist[8])
        if self.state ==9: #shrink
            print (transformlist[9])
        if self.state ==10: #mind
            print ("Meow?")
        if self.dextrous==True:
            print ("Potions:",self.potions)
            x=input("Do you want to drink all potions? ")
            if x=="no" or x=="No":
                print ("You did not drink any potions.")
            else:
                print ("You drank all your potions. ")
                print("Instantly, you see the timer on the clock rewind back in an unnatural fashion, hearing sounds of doors closing behind you.")
                self.time =self.time+self.potions
                print ("You regained ", self.potions, " bits of time.")
                self.potions = 0
                print ("Potions: 0")
        else:
            print("Your digits can't cling onto glass bottles, so no potions for ya.")

    def transformation(self): #HERE
        print ("---")
        if self.state==1: #ears
            print ("You stumble forward as a sudden pain tugs at your head.")
            print ("You grit your teeth as your ears start tingling.")
            print ("An uncomfortable, gut-wrenching screech attacks your ears.")
            pass
        if self.state==2: #unfinished transformation stages
            pass
        print("---")
    
    def currentstage(self):
        if self.time <=30 and self.time >24:
            self.state=0
        elif self.time<=27 and self.time >24:
            self.state=1
        elif self.time <=24 and self.time >21:
            self.state=2
        elif self.time <=21 and self.time >18:
            self.state=3
        elif self.time <=18 and self.time >15:
            self.state=4
        elif self.time <=15 and self.time >12:
            self.state=5
            self.atkbuff=1
        elif self.time <=12 and self.time >9:
            self.state=6
        elif self.time <=9 and self.time >6:
            self.state=7
        elif self.time <=6 and self.time >3:
            self.state=8
            self.atkbuff=2
        elif self.time <=3 and self.time >0:
            self.state=9
        else:
            self.state=10
        p1.transformation()





max_potions=5

p1=Player(0,30,0, 0, True,"doorroom", False,0)


#Enter is '  '