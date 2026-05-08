import tkinter as tk
import random

# Global variables
number = None
attempt = 1
max_attempts = 5

def start_game():
    global number, attempt
    try:
        end_num = int(entry_range.get())
        number = random.randint(1, end_num)
        attempt = 1
        label_result.config(text="Game Started! Guess the number.")
    except:
        label_result.config(text="Please enter a valid number")

def guess_number():
    global attempt

    if attempt > max_attempts:
        label_result.config(text=f"Game Over! Number was {number}")
        return

    n = entry_guess.get()

    if n.lower() == 'q':
        label_result.config(text="You quit the game")
        return

    try:
        n = int(n)
    except:
        label_result.config(text="Enter a valid number")
        return

    if n == number:
        label_result.config(text="🎉 Correct Guess!")
    elif n < number:
        label_result.config(text=f"Too low! Attempt {attempt}")
        attempt += 1
    else:
        label_result.config(text=f"Too high! Attempt {attempt}")
        attempt += 1

    if attempt > max_attempts:
        label_result.config(text=f"Game Over! Number was {number}")

# GUI Setup
root = tk.Tk()
root.title("Number Guessing Game")
root.geometry("400x300")

# Range input
tk.Label(root, text="Enter Range End:").pack()
entry_range = tk.Entry(root)
entry_range.pack()

# Start button
tk.Button(root, text="Start Game", command=start_game).pack(pady=5)

# Guess input
tk.Label(root, text="Enter your Guess:").pack()
entry_guess = tk.Entry(root)
entry_guess.pack()

# Guess button
tk.Button(root, text="Submit Guess", command=guess_number).pack(pady=5)

# Result label
label_result = tk.Label(root, text="", fg="blue")
label_result.pack(pady=10)

# Run app
root.mainloop()



# import random
# end_num=int(input("Range is starting from 1 so enter end number:- "))
# number=random.randint(1,end_num)
# i=1
# while i<=5:
#     n=(input(f"Attempt{i}:enter a number to guess correct number or press Q to quite the game:-"))
#     if n=="Q" or n=="q":
#         print("you quite the game")
#         break
#     n=int(n)
#     if (n==number):
#         print("you guess the correct number ")
#         break
#     elif n<number:
#          print("number is too less guess bigger number")
#          i+=1
#     else :
#         print("number is too big guess lesser number")
#         i+=1
# if n>5:
#     print(f"-----------Game Over-----------The correct Number was {number}")  