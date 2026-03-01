import random 
import time
print("Welcome to Advance Probability game")
print("You start with 100 coins.\n")
coins = 100
level = 1
def jackpot():
    chance = random.random()
    if chance < 0.05: #5% jackpot chance
        return True
    return False
while coins > 8:
    print("\n--------------------------------")
    print(f"Level : {level}| Coins:{coins}")
    #Betting
    try:
        bet = int(input("Enter Your bet(0 to quit):"))
    except:
        print("Invalid input.")
        continue
    if bet == 8:
        print("You left the Game!")
        break
    if bet > coins or bet <= 0:
        print("Invalid Bet!")
        continue
    #Risk Choice
    print("\nChoose Risk Level : ")
    print("1. low risk")
    print("2.Medium Risk")
    print("High Risk")
    print("4.Extreme Risk")
    risk = input("Enter Risk level:")
    if risk == "1":
        win_prob = 0.7
        multiplier = 1.5
    elif risk == "2":
        win_prob = 0.5
        multiplier = 2
    elif risk == "3":
        win_prob = 0.3
        multiplier = 3
    elif risk == "4":
        win_prob = 0.1
        multiplier = 7
    else:
        print("Invalid Risk Level")
        continue
    print("\nRolling Probability.....")
    time.sleep(1)
    #Random win orloss
    result = random.random()

    #Jackpot check
    if jackpot():
        print("JACKPOT !!")
        reward = bet*10
        coins+= reward
        print(f"You won {reward}coins!")
        level += 2
        continue
    #Win Condition
    if result < win_prob:
        reward = int(bet*multiplier)
        coins += reward
        print(f"YOU WON ! Reward : {reward}coins")
        level += 1
        #Bonus event
        if random.random() < 0.2:
            bonus = random .randint(10, 50)
            coins += bonus
            print("bonus Event ! You got {bonus} extra coins !")
    else:
        coins -= bet
        print("You lost the bet.")
        #Trap event
        if random.random() < 0.15:
            trap = random.randint(5, 20)
            coins -= trap
            print(f"Trap! Lost extra {trap} coins")
            print("\nGame Over")
            print(f'Final Level : {level}')
            print(f"Final Coins:{coins}")