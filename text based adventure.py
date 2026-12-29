
# shout out to b001 for making a video explaing classes :D 
class Potato:
    def __init__(self, health):
        self.health = health
# ^ this is subject to change and also i low-key will need to learn more about classes  ^
testc = Potato(100)
runtime = 1
dev = 1
import time
if dev == 1:
    print(testc.health) # lets fucking go :D :D so now i know how classes work
else:
    print("")
print("---------------------------------------------askreddit4name----------------------------------------------------");time.sleep(0.33)
print("---------------------------------------------------------------------------------------------------------------");time.sleep(0.33)
print("------------------------------------------------presents-------------------------------------------------------");time.sleep(0.33)
print("---------------------------------------------------------------------------------------------------------------");time.sleep(0.33)
print("---------------------------------------------------------------------------------------------------------------");time.sleep(0.33)
print("---------------------------------------------------------------------------------------------------------------");time.sleep(0.33)
print("-----------------ooooooooooooooooo-----0-----------------------------00000000000-------------------------------");time.sleep(0.33)
print("-------------------------0-------------0-----------------------------0---------0-------------------------------");time.sleep(0.33)
print("-------------------------0-------------0-----------------------------0---------0-------------------------------");time.sleep(0.33)
print("-------------------------0-------------0-----------------------------0---------0-------------------------------");time.sleep(0.33)
print("-------------------------0-------------0000000------0000000000-------00000000000-------------------------------");time.sleep(0.33)
print("-------------------------0-------------0-----0------0--------0-----------------0-------------------------------");time.sleep(0.33)
print("-------------------------0-------------0-----0------0--------0-----------------0-------------------------------");time.sleep(0.33)
print("-------------------------0-------------0-----0------0--------0-----------------0-------------------------------");time.sleep(0.33)
print("-------------------------0-------------0-----0------0000000000--------0-------0--------------------------------");time.sleep(0.33)
print("-------------------------0-------------0000000---------------0--------00000000---------------------------------");time.sleep(0.33)
print("---------------------------------------------------------------------------------------------------------------");time.sleep(0.33)
print("---------------------------------------------------------------------------------------------------------------");time.sleep(0.33)
print("---------------------------------------------------------------------------------------------------------------");time.sleep(0.33)
print("---------------------------------text based adventure game Tbag------------------------------------------------");time.sleep(0.33)
print("---------------------------------------------------------------------------------------------------------------");time.sleep(0.33)
print("---------------------------------------------------------------------------------------------------------------");time.sleep(0.33)
print("---------------------------------------------------------------------------------------------------------------");time.sleep(0.33)
print("---------------------------------------------------------------------------------------------------------------");time.sleep(0.33)
    # this part sets up your name and makes sure you dont name yourself "" , " " , "  " this is so you cant be nameless
print("")
print("")
while runtime == 1:
    print("hello welcome to tbag ")
    ccc = 0
    # i know this should be a class however i forget how classes work and dont want to look it up but
    # might in the future tho and based off what i learn in the future also might lowkey help aswell 
    while ccc == 0:
        cname = (str(input("what would you like to name your charicter ")))
        sl = 0
        while sl == 0:
            pp = (str(input(" do you want to name your charicter " + cname + " if yes type yes if no type no ")))
            if cname == (""):
                print("you have to put a name")
                sl += 1
            elif cname == (" "):
                print("come on you have to put more than a space")
                sl += 1
            elif cname == ("  "):
                print("do you get board of pressing space ")
                sl += 1
            elif pp == "yes":
                ccc += 1
                sl += 1
            elif pp == "no":
                print("okay lets give them a new name")
                sl += 1
            else:
                print("please type yes or no")
        # this following part is used to set the scene and make your first decsion
    print("hello welcome to tbag "+ cname + " i hope you enjoy this game :D ");time.sleep(5)
    print(" ")
    controls = input("do you want to know the commands, if so say yes ")
    if controls == "yes":
        print("yay okay so here are the commands")
        print("");time.sleep(0.5)
        print("first to select a thing type select then the thing")
        print("for example ''select mirror''")
        print("");time.sleep(1)
        print("type use then name of item")
        print("for example ''use rock'' ")
        print("");time.sleep(1)
        print("in order to head towards a place type go to then place")
        print("for example go to mirror")
    print("now ",cname," you are trapped in a room where there is a door in front of you and behind")
    print(" ")
    choice1 = 0
    doorcn1 = 0
    while doorcn1 == 0:
        
        doorc1 = input(" do you want to go through forwards or backwards ")
        if doorc1 == "forwards":
            doorcn1 += 1
            choice1 = 1
        elif doorc1 == "backwards":
            doorcn1 += 1
            choice1 = 2
        else:
            print("please pick forwards or backwards")
    if choice1 == 1:
        print("you go forwards towards the door and open it, There you find yourself in another room but with a mirror")
        print("is also in there")