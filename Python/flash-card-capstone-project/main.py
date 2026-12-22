from tkinter import *
import pandas
import random
BACKGROUND_COLOR = "#B1DDC6"
random_word={}
def next_card():
    global random_word
    random_word=random.choice(french_words_dict)
    canvas.itemconfig(word_text, text=random_word['French'], fill='black')
    canvas.itemconfig(title_text, text="French", fill='black')
    canvas.itemconfig(card_bg, image=front_card)
    window.after(3000, func=flip_card)
def flip_card():
      canvas.itemconfig(title_text, text="English", fill='white')
      canvas.itemconfig(word_text, text=random_word['English'], fill='white')
      canvas.itemconfig(card_bg, image=back_card)
window=Tk()
window.title("Flash card")
window.after(3000, func=flip_card)
window.config(padx=50, pady=50, bg=BACKGROUND_COLOR)
canvas=Canvas(width=800, height=526,highlightthickness=0, bg=BACKGROUND_COLOR)
front_card=PhotoImage(file='images/card_front.png')
back_card=PhotoImage(file='images/card_back.png')
card_bg=canvas.create_image(400, 263,image=front_card)
canvas.grid(column=0, row=0, columnspan=2)
title_text=canvas.create_text(400, 150, font=('Arial',40,'italic'))
word_text=canvas.create_text(400, 263, font=('Arial',60,'bold'))
right_image=PhotoImage(file='images/right.png')
wrong_image=PhotoImage(file='images/wrong.png')
wrong_button=Button(image=wrong_image, highlightthickness=0, command=next_card)
wrong_button.grid(column=1, row=1)
right_button=Button(image=right_image, highlightthickness=0, command=next_card)
right_button.grid(column=0, row=1)
french_words=pandas.read_csv('data/french_words.csv')
french_words_dict=french_words.to_dict(orient="records")
next_card()
window.mainloop()
