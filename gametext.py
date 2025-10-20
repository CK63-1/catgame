f=open("./catgame/catgame.txt","r")

#print (arr2)


def extr_lines(file_path, start_line, end_line):
    try:
        with open(file_path, 'r') as file:
            lines = file.readlines()
            # Ensure the start and end line numbers are within valid bounds
            start_line = max(1, start_line)
            end_line = min(end_line, len(lines))
            
            # Extract the specified lines
            extracted_lines = lines[start_line - 1:end_line]
            
            return extracted_lines
    except FileNotFoundError:
        return "File not found"
    except Exception as e:
        return str(e)



transformlist=[
    "You're still human. Emphasis on the 'still', 'cuz you know that's gonna change very soon.",
    "A pair of cute cat ears adorn your head. Well, at least your hearing is better.",
    "What a fluffy neck! Your little triangular nose looks quite nice too. Still, you gotta get out of here quick.",
    "Hey, at least you're not overheating. Your feet feel kinda itchy...",
    "You're gonna have to walk tiptoe from now on. Better hold on to those potions, you may not be able to use them later!",
    "Perhaps you could try using your tail as a weapon? to hold your potions?",
    "Well there goes the potions. On the bright side, you have claws now. Maybe you could lockpick with them?",
    "That muzzle may seem unnatural, but you will have to get used to it. ",
    "You can't help but wonder about the final boss looming at the end of the maze. Can you fight it on all fours?",
    "You're shrinking. You've got to get out of here before your mind fades..."               
]


def takefromtxt(x):
    if x=="opening1":
        extracted_lines = extr_lines("./catgame/catgame.txt", 4, 6)
    if x=="opening2":
        extracted_lines = extr_lines("./catgame/catgame.txt", 10, 16)
    if x=="quadratic game first intro":
        extracted_lines = extr_lines("./catgame/catgame.txt", 20, 26)
    if x=="quad_right":
        extracted_lines = extr_lines("./catgame/catgame.txt", 29, 30)
    if x=="quad_wrong":
        extracted_lines = extr_lines("./catgame/catgame.txt", 33, 40)
    if x=="quad_skip":
        extracted_lines = extr_lines("./catgame/catgame.txt", 43, 49)
    if x=="monster_intro":
        extracted_lines = extr_lines("./catgame/catgame.txt", 52, 55)  
    if x=="monster_encounter":
        extracted_lines = extr_lines("./catgame/catgame.txt", 58, 61)
    if x=="monster_win":
        extracted_lines = extr_lines("./catgame/catgame.txt", 64, 66)     

    if isinstance(extracted_lines, list):
        for line_number, line in enumerate(extracted_lines, start=2):
            print(f"  {line.strip()}")
    else:
        pass







f.close