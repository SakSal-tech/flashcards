import os
from tkinter import *
import random
#use panda to read from CSV
import pandas
from pandas.errors import EmptyDataError

BACKGROUND_COLOR = "#B1D0C6"  # constant background colour
current_card = {}
to_learn = {}
try:
    # create a data frame
    # change the dataframe to read from only the unkown words instead of reading from french_words file
    filename = os.stat("words_to_learn.csv")
    if filename.st_size == 0:
        print("File ois empty")
    data = pandas.read_csv("words_to_learn.csv")
    # if you print the data frame, it will print a nicely formatted table with row names
#print(data)
except (FileNotFoundError, EmptyDataError, KeyError):  # if the to learn file is deleted open the original file
    original_data = pandas.read_csv("french_words.csv")
    to_learn = original_data.to_dict(orient="records")  # set the to learn to the original french file
# create a dictionary from the data fame for to learn words
else:  #
    # set to let to the da from to learn file as above
    to_learn = data.to_dict(orient="records")


# This will print the words as a dictionary with French and English keys, Add the parameter orient to records get
# each column values word and its meaning. Check Python doc print(to_learn) create an empty dict so later make it
# global so different functions can access
def next_card():
    # global because I want it the flip_card function to use it and does not need to regenerate the random word
    global current_card, flip_timer
    global to_learn
    if len(to_learn) > 0:
        current_card = random.choice(to_learn)
        original_data = pandas.read_csv("french_words.csv")
        to_learn = original_data.to_dict(orient="records")  # set the to learn to the original french file
    # change the Title
    canvas.itemconfig(card_title, text="French", fill="black")
    canvas.itemconfig(card_word, text=current_card["French"])
    # flip the card back to front card after it has been flipped in the other functions
    canvas.itemconfig(card_background, image=card_front_img)
    flip_timer = window.after(3000, flip_card)  # to force it to wait for 3 seconds


def flip_card():
    canvas.itemconfig(card_title, text="English", fill="white")
    canvas.itemconfig(card_word, text=current_card["English"])
    # in the main section card_background is set to the front card so flip it to card_back
    canvas.itemconfig(card_background, image=card_back_img)


# This function removes the current card that user clicked the known button from the list of to learn cards
def is_known():
    # get hold of the t learn dictionary then remove current card
    if len(to_learn) > 0:
        to_learn.remove(current_card)

    else:
        print("File is empty")

    # after current card is removed, call the next card to display the next card
    # save the words to learn in a csv file
    data_to_learn = pandas.DataFrame(to_learn)

    data_to_learn.to_csv("words_to_learn.csv")
    next_card()


#create window
window = Tk()
window.title("Flashy")

window.config(padx=50, pady=50, background=BACKGROUND_COLOR)
# Canvas allows to put many elements on the window on top of each other
# wait 3 seconds then flip the card byt calling the function flipcard
# flip timer will be used if used click the button many times, then it will be cancelled
flip_timer = window.after(3000, func=flip_card)
canvas = Canvas(width=800, height=526)
#Photo image class will need the file name
card_front_img = PhotoImage(file="card_front.png")
card_back_img = PhotoImage(file="card_back.png")

#put the image in the center of the canvas. Set x and y it half of the canvas
card_background = canvas.create_image(400, 263, image=card_front_img)
# font will be a tuple
card_title = canvas.create_text(400, 150, text="Title", font=("Ariel", 40, "italic"))
card_word = canvas.create_text(400, 263, text="Word", font=("Ariel", 60, "bold"))
canvas.config(bg=BACKGROUND_COLOR, highlightthickness=0)
# specify the grid. column span because otherwise the check button is getting out of the under canvas. Canvas should start at column 0 and end column 2
canvas.grid(row=0, column=0, columnspan=2)

# This will be the button user clicks if they do not know the word
cross_image = PhotoImage(file="wrong.png")
# get rid of the background around the border of buttons by changing the thickness
unknown_button = Button(image=cross_image, highlightthickness=0, command=next_card)
unknown_button.grid(row=1, column=0)
check_image = PhotoImage(file="right.png")
known_button = Button(image=check_image, highlightthickness=0, command=is_known)
known_button.grid(row=1, column=1)

next_card()

window.mainloop()
