import time

from games import *



# Define quadratic algebra solver function
def solve_quadratic(a, b, c):
    # Implement your quadratic solver logic here
    # Return the solutions or None if there are no real solutions
    pass

'''
# Define transformation stages
transformation_stages = [
    "placeholder ears",
    "placeholder feet",
    "placeholder fur",
    "placeholder muzzle",
    "placeholder shrink 1",
    "placeholder claws",
    "placeholder null",
    "placeholder shrink 2"
    # Add more stages as needed
]

# Check transformation
if character_time % 4 == 0 and transformation_stage < len(transformation_stages):
    print(f"You fall to the ground. - {transformation_stages[transformation_stage]}.")
    transformation_stage += 1
'''


# Main game loop





def main():
    clear()
    takefromtxt("opening1")
    pressenter()
    takefromtxt("opening2")
    time.sleep (3)
    print ("3")
    time.sleep (1)
    print ("2")
    time.sleep(1)
    print ("1")
    time.sleep(1)
    print ("'Your time now starts. Hurry.'")
    print ("The source of the voice shoves you through the door, locking it behind you.  ")
    pressenter()
    clear()
    game()

if __name__ == "__main__":
    main()