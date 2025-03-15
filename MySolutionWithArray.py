from tkinter import *
import random
import csv

BACKGROUND_COLOR = "#B1D0C6"  # constant background colour
flashList = []
current_card = []
with open("flashcard.csv", "r") as flash_card:
    f_card = csv.reader(flash_card)

    for word in f_card:
        flashList.append(word)
random_word = random.choice(flashList)

def ReadFlashcards():
    global flip_timer
    global random_word
    window.after_cancel(flip_timer)  # invalidate the timer? callback function once after a delay milliseconds.
    # When the program runs after some seconds the after method call.
    # generating a new random word
    random_word = random.choice(flashList)

    canvas.itemconfig(kWord, text=random_word[
        0],
                      fill="black")  # change the kWord text to dhow the random word from the function when the button is clicked.
    canvas.itemconfig(canvas_image, image=card_front_img)

    # if you click the button many times it will give the first one meaning so added flip timer to wait for another 30 seconds
    flip_timer = window.after(1000, func=flip_card)
    return random_word[1]


def flip_card():
    global current_card
    global flashList
    #current_card = random.choice(flashList)
    current_card = random_word[1]
    print(current_card)
    canvas.itemconfig(title, text="Meaning", fill="white")
    canvas.itemconfig(canvas_image, image=card_back_img)

    canvas.itemconfig(kWord, text=current_card)

def isKnown():
    New_List =[]
    if len(flashList) == 0:
        go

    else:
        flashList.remove(random_word)
        New_List = flashList.copy()
        ReadFlashcards()

# for word in flashList:
        # New_List.append(word)
        with open("tolearn.csv", "w") as to_learn:
            ToLearn = csv.writer(to_learn)
            ToLearn.writerow(New_List)








window = Tk()  # to create a window
window.title("Flash Cards")
window.config(padx=50, pady=50, background=BACKGROUND_COLOR, width=800, height=526)
# after 3000 ms call the function
flip_timer = window.after(1000, func=flip_card)
#canvas lets you put many items as long as you specify the position
canvas = Canvas(width=800, height=526)
card_front_img = PhotoImage(file="card_front.png")
# put the image as half of the canvas. create_image takes as tuple
canvas_image = canvas.create_image(400, 263, image=card_front_img)
# Instead of using a windoes the image is used
#canvas.create_window(0, 0, height=200, width=200)
# because the right button is going to the right. Both buttons need to be under the image
canvas.grid(row=0, column=0, columnspan=2)  # column span  means how many columns it will take
# make the background colour and the image colour the same. to get rid of the line around the image make the highligh
# thickness to 0.
canvas.config(background=BACKGROUND_COLOR, highlightthickness=0, relief='sunken')
title = canvas.create_text(200, 30, text=" GCSE Computer Science", font=("Areal", 18, "bold"))
kWord = canvas.create_text(200, 90, text="Keyword", font=("Areal", 14, "italic"))

# I had this as a normal button but changed to image
#wrong = Button(background="red", height=5, width=15, text="WRONG", command=ReadFlashcards)
wrong_image = PhotoImage(file="wrong.png")
wrong = Button(image=wrong_image, highlightthickness=0, command=ReadFlashcards)
# wrong.place(x=50, y=300)
# instead of x and y, use grid
wrong.grid(row=1, column=0)

right_image = PhotoImage(file="right.png")
right = Button(image=right_image, highlightthickness=0, command=isKnown)
right.grid(row=1, column=1)
card_back_img = PhotoImage(file="card_back.png")

ReadFlashcards()
#flip_card()

window.mainloop()
