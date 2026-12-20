runtime = 1
dev = 0
import time
while runtime == 1:
    print("hello welcome to tbag ")
    ccc = 0
    while ccc == 0:
        cname = (str(input("what would you like to name your charicter ")))
        
        pp = (str(input(" do you want to name your charicter " + cname + " if yes type yes if no type no ")))
        
        sl = 0
        while sl == 0:
            if pp == "yes":
                ccc += 1
                sl += 1
            elif pp == "no":
                print("okay lets give them a new name")
                sl += 1
            else:
                print("please type yes or no")
    print("test");time.sleep(5)