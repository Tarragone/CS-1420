def partycred():
    global tcred
    tcred -= 3*tpirates
    return tcred
def capcut():
    global tcred
    global yondcut
    global quillcut
    yondcut = .13*tcred
    tcred -= yondcut
    quillcut = .11*tcred
    tcred -= quillcut
    return tcred
    return yondcut
    return quillcut
def everycut():
    global tcred
    global yondcut
    global quillcut
    global pcred
    global pcut
    pcut = tcred/(tpirates+2)
    yondcut += pcut
    quillcut += pcut
    pcut += 3
    return yondcut
    return quillcut
    return pcut

tpirates=input("How many pirates be sharing in the plunder? ")
tpirates=int(tpirates)
tcred=input("How many credits have these pirates plundered?")
tcred=int(tcred)
print()
print()
if tcred > 0:
    if tpirates >-1:
        if tcred > tpirates*3+1:
            print(f"{tpirates} are to split {tcred} credits amongst themselves, and the captains.")
            print("each pirate given 3 credits for the night")
            print(f"The two captains each take a share for themselves while the crew is away")
            print(f"Yondu takes 13% of the total and quill 11% of whats left")

            partycred()
            capcut()
            everycut()


            print()
            print()
            if tpirates !=0:
                print(f"after splitting up the credits, each pirate has gotten {pcut:.2f} credits.")
            else:
                print("Because there were no pirates, Yondu and Quill just split the credits amongst themselves.")
            print(f"Yondu has gotten {yondcut:.2f} credits")
            print(f"and Quill {quillcut:.2f}")
        else:
            print("THe pirates didn't get enough credits to split amongst themselves.")
    else:
        print("You can't have negative pirates, you fool")
else:
    if tcred == 0:
        print("unfortunate for the pirates, they suck and didn't manage to get any credits. :( ")
    else:
        print("the pirate lost credits and are now in debt")
