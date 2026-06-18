import random

board = []

for i in range(9):
    row = []

    for j in range(9):
        row.append("~")

    board.append(row)

def display_ocean():
    for row in board:
        print(" ".join(row))

player_row = 4
player_column = 4

direction = "N"
sonar_contact = False
turn_counter = 0

board[player_row][player_column] = "P"

print("\nOcean")

# for row in board:
#     print(" ".join(row))
display_ocean()

sub_row = random.randint(0,8)
sub_column = random.randint(0,8)

sub_row1 = random.randint(0,8)
sub_column1 = random.randint(0,8)

sub_row2 = random.randint(0,8)
sub_column2 = random.randint(0,8)

sub_row3 = random.randint(0,8)
sub_column3 = random.randint(0,8)

def move_submarines(sub_row,sub_column):
    enemy_move = random.choice(["W","A","S","D"])
    if enemy_move == "W":
        if sub_row > 0:
            sub_row -= 1
    elif enemy_move == "S":
        if sub_row < 7:
            sub_row += 1
    elif enemy_move == "A":
        if sub_column > 0:
            sub_column -= 1
    elif enemy_move == "D":
        if sub_column < 7:
            sub_column += 1

    return sub_row,sub_column


def sonar_scan(sub_row,sub_column,player_row,player_column):

    if abs(sub_row - player_row)<=2 and abs(sub_column - player_column)<= 2:
        print("contact detectd \n")
        print("Enemy submarine located at :")
        print(sub_row,sub_column)

        board[sub_row][sub_column]="?"
        return True
    else:
        print("No enemy detected nearby!")
        return False

def firing_mechanism(
        sub_row,
        sub_column,
        direction,
        player_row,
        player_column
):
    if direction == "N":
            for r in range(player_row -1,-1,-1):
                if r == sub_row and player_column == sub_column:
                    print("we hit!!!")
                    return True
                    break
    elif direction == "S":
        for r in range(player_row+1,9,+1):
            if r == sub_row and player_column == sub_column:
                print("We hit")
                return True
                break
    elif direction == "E":
        for c in range(player_column+1,9,+1):
            if c == sub_column and player_row == sub_row:
                print("We hit")
                return True  
                break          
    elif direction == "W":
        for c in range(player_column-1,-1,-1):
            if c == sub_column and player_row == sub_row:
                print("We hit")
                return True 
                break
    else:
        return False

print("testing")
print(sub_row,sub_column)

print("Player position")
print(player_row,player_column)

torpedoes = 3
hit = 0

while torpedoes>0 and hit == 0: 
    if turn_counter>0 and turn_counter%3 == 0:
        if sonar_contact:
            board[sub_row][sub_column] = "~"
            sonar_contact = False

        sub_row,sub_column = move_submarines(
            sub_row,
            sub_column
        )
        print("Enemy Moved")
        print(sub_row,sub_column)
        

        
    print(f"\nDirection: {direction}")
    print("Player position")
    print(player_row,player_column)
    print(f"Torpedoes: {torpedoes}")
    print("1. Fire")
    print("2. Move")
    print("3. Sonar Scan")

    choice = int(input("Input Your choice\n"))

    if choice == 1:    
        turn_counter += 1
        print("\nTorpedoes Left are ",torpedoes)
        torpedoes -= 1
        hits = False
        
        hits = firing_mechanism(
            sub_row,
            sub_column,
            direction,
            player_row,
            player_column
        )
        

        if hits:
            print("Its a hit captain!!!!")
            hit = 1
        else:
            print("We missed captain!!")
        
    
    elif choice == 2:
        turn_counter += 1
        move = input("\nMove (W/A/S/D): ").upper()

        board[player_row][player_column] = "~"

        if move == "W":
            if player_row > 0:
                player_row -= 1
                direction = "N"
            else:
                print("Northern Boundary reached!!")
        elif move == "S":
            if player_row < 8:
                player_row += 1
                direction = "S"
            else:
                print("Southern Boundary reached!!")
        elif move == "A":
            if player_column > 0:
                player_column -= 1
                direction = "W"
            else:
                print("Western Boundary reached!!")
        elif move == "D":
            if player_column < 8:
                player_column += 1
                direction = "E"
            else:
                print("Eastern Boundary reached!!")

        board[player_row][player_column] = "P"    

        

    elif choice == 3:
        turn_counter += 1

        print("\nSonar scan Initiated")
        sonar_contact = sonar_scan(
            sub_row,
            sub_column,
            player_row,
            player_column
        )

    display_ocean()

    
# print("\nOcean")

# display_ocean()


if torpedoes == 0 and hit == 0:
    print("\nOut of Torpedoes Captain!!!! \n MISSION FAILED!!!!")
elif hit == 1:
    print("We hit captain!!!!!")

