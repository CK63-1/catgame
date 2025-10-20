from other import *


#Problems to be resolved: checkalive doesn't work properly, some euqations show up strangely
#potions don't work, tf stages goes to 1 immediately(prob solved)

import random


def game():
    gameloop=True
    while gameloop: #EVERY TURN
        print ("------")
        p1.rooms +=1
        print ("Room number:",p1.rooms)
        if p1.rooms==1:
            print ("You feel your way through the labyrinth and come across a door.")
            print ("It clicks open.\n")
            time.sleep(1)
        if random.randint(1,5)==4 or p1.rooms==1: #guaranteed potion on turn 1
            print ("You found a potion!")
            p1.potions +=1
        if p1.rooms==16:
            print("Yeah, it's getting kinda boring.")
            print ("You see a big red button on the wall. Do you want to push it? ")
            buttonpush=input ("1. Touch it 2: Leave it alone")
            if buttonpush== "1":
                print ("A potion materialises in your hands. Sweet!")
                print ("This one's kinda special. It's a hot pink.")
                print ("It doesn't slip in your hands. ")
            else:
                print ("You decided not to push the button. Better to be safe than sorry. \n")
                p1.trueending = True
        else:

            print ("You see a button on the wall. Do you want to push it?")
            buttonpush=input ("1. Touch it 2: Leave it alone")
            if buttonpush== "1":
                if random.randint(1,20) ==2:
                    print ("A potion materialises in your hands. Sweet!")
                    if p1.dextrous==False:
                        print ("Unfortunately, your clumsy paws can't hold onto the potions.")
                        print ("It crashes to the ground, shattering into smithereens.")
                        print("Better not step on that. Youch.")
                    else:
                        p1.potions+=1
                elif random.randint(1,8)==5:
                    print ("A puff of smoke spreads through the room.")
                    try:
                        print (monsterlist[random.randint(0,6)]," materialized in front of you!")
                    except IndexError:
                        print(monsterlist[7]," materialized in front of you!")
                    print ("\n You let out a devastating punch. ")
                else:
                    print ("Nothing happened. \n")
            else:
                print ("You decided not to push the button. \n")
            pressenter()
        print("------")
        # Check if the player has found the maximum number of potions
        if p1.potions < max_potions:
          # Generate a random chance of finding a potion
            found_potion = random.randint(1, 10) 
        if found_potion==1 and p1.dextrous==True:
            p1.potions += 1
            print("You found a potion on the ground! ")

        p1.printstate()
        pressenter()
        print("------")
        if random.randint(1,10)==1:
            monster()
        else:
            quadratics()

        p1.currentstage()
        checkalive()
        if p1.rooms==20:
            print ("You push open the last door, staring into pitch-black.")
            gameloop=False
    endings()
      # Generate random quadratic equation parameters, note that the answer MUST BE A WHOLE NUMBER

def quadratics():

    num1 = random.randint(-10, 10)
    num2 = random.randint(-10, 10)

    if num2 < num1:
        placeholdernum =num1
        num1=num2
        num2 = placeholdernum

    if random.randint (1,10)==1:
        multiple= random.randint(1,10)
    else:
        multiple=1

    # The equation will be in the form ax^2 + bx + c = 0
    # where a, b, and c are integers
    b = -(num1 + num2)

    if random.randint (1,5)==3:
        a = 1  # The coefficient of x^2 (can be any non-zero integer)
        c = num1 * num2  # 
    else:
        c = num1 * num2
        quadloop=True
        while quadloop:
            a= random.randint (2,8)
            a_tester = c / a
            if int_replacement(a_tester):
                c= a_tester
                quadloop = False
    




    a *=multiple
    b *=multiple
    c *=multiple

    # Present the quadratic equation to the player

    if p1.rooms ==1:
        takefromtxt("quadratic game first intro")

    print ("\nEtched on the door is a question:")
    print(f"{a}x^2 + {b}x + {c} = 0") #edit this
    print ("The keypad on the door lights up.")
    print ("Remember: smaller number first:")


  

    correctanswer=str(num1)+","+str(num2)
    ansloop=True
    while ansloop: 
        # Player's input
        player_answer = input("Enter your answer (comma-separated roots or 'skip' to lose 2 segments of time): ")
        # Check if the player wants to skip
        
        try:
            if player_answer.lower() == "skip":
                p1.time -= 2
                takefromtxt("quad_skip")
                ansloop=False

            # Check if the roots are correct
            if player_answer==correctanswer:
                takefromtxt("quad_right")
                p1.time -= 1
                p1.rooms += 1
                p1.currentstage()
                ansloop=False
                checkalive()
            else:
                takefromtxt("quad_wrong")
                p1.rooms +=1
                p1.time -= 3
                ansloop=False   
    

        except ValueError:
            print("Invalid input. Please enter comma-separated roots or 'skip'.")

 


def monster(): #box monsters
    print ("In front of you sits three boxes. All of them are cardboard, and easily opened.")
    print ("Knowing how this place is, you should probably pick a box. ")
    print ("However, you have no way of knowing which box is alright to touch.")
    print ("Which box do you choose?")
    correctbox=random.randint(1,3)
    playerbox=int(input("Input a number from 1 to 3 here:"))
    print ("You reach for the box.")
    time.sleep(1)
    if correctbox == playerbox:
        print ("Reaching in, your hand grazes upon the metal. Gently lifting the key up, you smile.")
        print ("You unlock the door.")
    else:
        takefromtxt("monster_encounter")

        num1 = random.randint(-10, 10)
        num2 = random.randint(-10, 10)
        num3 = random.randint(-10, 10)

        #what if I make a quadratic then a cubic?
        a1=1
        b1=-(num1+num2)
        c1=num1*num2

        #(a1x^2 + b1x +c1)(x - num3)
        a2=a1
        b2= b1 + a1*-num3
        c2= c1 + b1*-num3
        d2=c1 * -num3

        if num1>num2:
            transition=num1
            num1=num2
            num2=transition
        if num2>num3:
            transition=num2
            num2=num3
            num3=transition

        print ("'To open, enter the answer to this:'",a2,"x^3 + ",b2,"x^2 + ",c2,"x + ",d2)
        print ("Note: Use the factor theorem. The game character (Aspen) is assumed to know this.")
        print ("All answers are relatively small integers.")
        print ("Remember: smaller number first.")
