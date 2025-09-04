pos1 = "1"
pos2 = "2"
pos3 = "3"
pos4 = "4"
pos5 = "5"
pos6 = "6"
pos7 = "7"
pos8 = "8"
pos9 = "9"

print("")
print("welcome to Tic Tac Toe!")
print("type  a number from 1 to 9 to place your mark")
print("get three in a row to win")
print("good luck!")
print("")

print(f"       |       |       ")
print(f"   {pos1}   |   {pos2}   |   {pos3}   ")
print(f"_______|_______|_______")
print(f"       |       |       ")
print(f"   {pos4}   |   {pos5}   |   {pos6}   ")
print(f"_______|_______|_______")
print(f"       |       |       ")
print(f"   {pos7}   |   {pos8}   |   {pos9}   ")
print(f"       |       |       ")

umove = input("")
pos1= " "
pos2= " "
pos3= " "
pos4= " "
pos5= " "
pos6= " "
pos7= " "
pos8= " "
pos9= " "
#first move
if 1 == 1:
    if umove == "1":
        pos1 = "O"
        pos5 = "X"
    if umove == "2":
        pos2 = "O"
        pos1 = "X"
    if umove == "3":
        pos3 = "O"
        pos5 = "X"
    if umove == "4":
        pos4 = "O"
        pos1 = "X"
    if umove == "5":
        pos5 = "O"
        pos1 = "X"
    if umove == "6":
        pos6 = "O"
        pos9 = "X"
    if umove == "7":
        pos7 = "O"
        pos5 = "X"
    if umove == "8":
        pos8 = "O"
        pos9 = "X"
    if umove == "9":
        pos9 = "O"
        pos5 = "X"


    print(f"       |       |       ")
    print(f"   {pos1}   |   {pos2}   |   {pos3}   ")
    print(f"_______|_______|_______")
    print(f"       |       |       ")
    print(f"   {pos4}   |   {pos5}   |   {pos6}   ")
    print(f"_______|_______|_______")
    print(f"       |       |       ")
    print(f"   {pos7}   |   {pos8}   |   {pos9}   ")
    print(f"       |       |       ")
