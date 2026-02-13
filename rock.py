import random

game = ["가위", "바위", "보"]
win = {
       "가위": "보",
       "바위": "가위",
       "보": "바위"
      }

computer = random.choice(game)
user = input("가위 바위 보!: ")

if user not in game:
    print("제대로 내세요.")
else:
    print(f"컴퓨터: {computer}")
    print(f"유저: {user}")

    if computer == user:
        print("무승부")
    elif win[user] == computer:
        print("유저 승!")
    else:
        print("컴퓨터 승!")