import random
print("Welcome to the lucky probability Game !")
print("----------------------------")
score = 0
while True:
    print("\nChoose difficulty level : ")
    print(" 1.Easy (High chance of winning)")
    print("2.Medium")
    print("3. Hard (Low Chance of winning)")
    print("4.Exit")
    choice = input("Enter your choice : ")
    if choice == "4":
        print(f"\nFinal score : {score}")
        print("Thanks for Playing ! :)")

    #set probability based on difficulty
    if choice == "1":
        win_probability = 0.7
    elif choice == "2":
        win_probability = 0.5
    elif choice == "3":
        win_probability = 0.3
    else:
        print("Invalid Choice !")
        continue
    #Player picks no. 4
    player_number = int(input("Pick a number b/w 1 and 10 :"))
    #Computer random no.
    computer_number = random.randint(1, 10)
    print(f"Computer picked : {computer_number}")
    #Probability Check
    luck = random.random() #Generated No. b/w 0 and 1
    #Game Logic
    if player_number == computer_number and luck <= win_probability:
        print("You WON this round !")
        score += 18
    else:
        print(":( You lost this round")

    print("Current Score :",score)