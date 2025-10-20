import time
import os
from player import *


monsterlist=[
    "A sneaky fox", 
    "An otter with gills", 
    "A three eyed rat", 
    "A hungry kobold", 
    "A kangaroo with boxing gloves",
    "A disgruntled meerkat",
    "An overjoyed jackalope",
    "A surprised, displaced bobcat"
    ]



def pressenter():
    input("Press enter to continue")

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


def checkalive(): # if the time is zero, The main character will lose their memory. This is one of the game overs.
    if p1.time <1:
        end(1)


def endings():
    p1.place = "dragonroom"
    print ("You pry open the last door. ")
    print ("Ahead stands a truly monstrous beast. ")
    print ("It flaps its wings lazily in the pitch-black room.")
    print ("Suddenly, an eye opens. Yellow with the brighness of the sun, it stares at you.")
    print ("Another eye opens. Then another one.")
    print ("All eight of its monstrous eyes turn to stare at you as it rises from its resting place")
    print ("With a deafening roar, chunks of rock fall from the cavern ceiling. You have to get out of here quick.")
    print ("\n You grip your sword, ready to face it on. ")
    pressenter()
    clear()
    boss_hitpoint=20
    print("Boss HP: 20  Time left:", p1.time)
    print("1. Attack the eye. \n 2. Dodge the fireball.")
    q1= input ("What would you like to do? (choose a number)")
    if q1 == "1":
        print("You look nearby for something you can throw. You find a rock and lob it at the monster's eye.")
        print ("It lets out a deafening roar, stumbling back.")
        boss_hitpoint -=1
    else:
        print ("You attempt to dodge the attack, but fail.")
        print ("You hunch forward, clutching your arm.")
        p1.time -=1
        p1.currentstage()
        checkalive()
    print ("\n It is then when you noticed a pile of fluff moving behind the dragon.")
    print ("Another boss? It can't be. You brace yourself as the fluff starts to move.")
    print ("No... It isn't hostile. What could it be?")
    print ("You look closer")
    print ("\nA pile of CATS?")
    time.sleep(2)
    print ("They look suspiciously similar. Similar to you.")
    print ("The dragon attacks you again. A tail whip this time. ")
    print("Boss HP:",boss_hitpoint,"  Time left:", p1.time)
    print("1. Jump. \n 2. Sidestep.")
    q2= input ("What would you like to do? (choose a number)")
    if q2 == "1":    
        print ("You jump upwards, hoping the long tail doesn't hit you. ")
        print ("The soles of your feet barely graze the tail, but that is enough to knock you over.")
        print ("You struggle to get up, and just then the dragon swipes at you.")
        print ("You collapse back on the ground.")
        p1.time -=2
        p1.currentstage()
        checkalive()
    if q2 == "2":
        print ("You sidestep the dragon's tail attack, hoping that it doesen't hit.")
        print ("It missed barely by a few centimetres.")
        print ("You leap backwards, just as the dragon swipes at you.")
        print ("Hopefully you can win this.")
    print ("You see the dragon struggle against something. Chains? Invisible ones?")
    print ("All of a sudden, a figure appears inside the room. ")
    print ("They spoke with a gentle voice towards the dragon. The voice at the start must be her.")
    print ("'The figure' turned to look at you. Perhaps she was the commander of the dragon?")
    print ("She stared into your eyes before lifting her left hand.")
    print ("The dragon started to struggle.")
    if p1.trueending==False:
        end(2)
    else:
        end(3)


def int_replacement(num):
    # Check if the float is equal to its integer representation
    return num == int(num)







def end(x):
    if x==1:
        p1.state=10
        print ("You stumble to the ground and your head starts to spin.")
        print ("An unnatural dizziness starts to overtake you.")
        print ("As if you were losing your mind.")
        print ("This definitely could not be happening. ")
        if p1.place=="puzzleroom":
            print ("You stare helplessly at the clock.")
        if p1.place== "monsterroom":
            print ("The monster flashes a sinister grin.")
        if p1.place== "dragonroom":
            print ("'Another one down. I thought this one would finally solve the puzzle.'")
            print ("The dragon rolled its eyes.")
        print ("No, you're not gonna forget who you are, you're not gonna forget what you were...")
        print ("... It is as if the magic that had turned you into a feline was slowly draining your memories out.")
        print ("You couldn't let this happen, you certainly did not want to die, but now...")
        print ("\n Do you remember your name?")
        time.sleep(5)
        print ("It's...")
        time.sleep (0.5)
        print ("It's...")
        time.sleep(1)
        print ("Uh...")
        time.sleep (2)
        print ("'Meow?'")
        print ("\n Ending 1: Get cat-ified idiot")
        print ("You lost. Try again?")
        sys.exit(0)
    if x==2: # neutral reached-the-end ending
        print("For a second, it's seem to have escaped from its mental bounds.")
        print ("However, it resumed staring at you with a sinister glare.")
        print ("'Thank you for pressing the button in the maze! I was afraid the spell would run out.'")
        print ("The dragon lunged at you.")
        print("Boss HP:",18,"  Time left:", p1.time)
        print("1. Run. \n 2. Shout.")
        input ("What would you like to do? (choose a number)")
        print ("It doesn't matter what you chose, you did both anyway.")
        print ("Seeing a small crack in the wall, you dove into it.")
        print ("You fall into pitch-black.")
        print ("You wake up in the middle of a desert.")
        print ("Wou have no clue where you are.")
        print ("At least you're human now.")
        print ("Time to see if the world has returned to normal...")
        time.sleep(2)
        print ("Ending 2: Where the hell are you?")
        print ("There is a better ending. Try again?")
        sys.exit(0)
    if x==3: #secret ending
        print ("Th dragon stands up, staring down at the figure.")
        print ("The figure looks at it in shock. ")
        print ("'Ah, so I remember... You were the one who trapped me here.' The dragon growled.")
        print ("'I know you can't control me any longer. You need the powers of the maze to do so.'")
        print ("'You told us young mathmematicians that you would grant us great power. And you lied, of course.'")


#testing zone
'''
a=12
aa=str(a)+","+str(12)
print (aa)
'''