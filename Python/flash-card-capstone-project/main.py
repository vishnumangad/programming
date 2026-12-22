from tkinter import *
import pandas
import random
BACKGROUND_COLOR = "#B1DDC6"
french_words_dict={}
try:
    french_words=pandas.read_csv('data/words_to_learn.csv')
except FileNotFoundError:
     original_data=pandas.read_csv('data/french_words.csv')
     french_words_dict=original_data.to_dict(orient="records")
else:
    french_words_dict=french_words.to_dict(orient="records")
random_word={}

def next_card():
    global random_word, flip_timer
    window.after_cancel(flip_timer)
    random_word=random.choice(french_words_dict)
    canvas.itemconfig(word_text, text=random_word['French'], fill='black')
    canvas.itemconfig(title_text, text="French", fill='black')
    canvas.itemconfig(card_bg, image=front_card)
    flip_timer=window.after(3000, func=flip_card)
def flip_card():
      canvas.itemconfig(title_text, text="English", fill='white')
      canvas.itemconfig(word_text, text=random_word['English'], fill='white')
      canvas.itemconfig(card_bg, image=back_card)
def is_known():
     french_words_dict.remove(random_word)
     data=pandas.DataFrame(french_words_dict)
     data.to_csv('data/words_to_learn.csv', index=False)
     next_card()
window=Tk()
window.title("Flash card")
flip_timer=window.after(3000, func=flip_card)
window.config(padx=50, pady=50, bg=BACKGROUND_COLOR)
canvas=Canvas(width=800, height=526,highlightthickness=0, bg=BACKGROUND_COLOR)
front_card=PhotoImage(file='images/card_front.png')
back_card=PhotoImage(file='images/card_back.png')
card_bg=canvas.create_image(400, 263,image=front_card)
canvas.grid(column=0, row=0, columnspan=2)
title_text=canvas.create_text(400, 150, font=('Arial',40,'italic'))
word_text=canvas.create_text(400, 263, font=('Arial',60,'bold'))
known_image=PhotoImage(file='images/right.png')
unknown_image=PhotoImage(file='images/wrong.png')
unknown_button=Button(image=unknown_image, highlightthickness=0, command=next_card)
unknown_button.grid(column=1, row=1)
known_button=Button(image=known_image, highlightthickness=0, command=is_known)
known_button.grid(column=0, row=1)

next_card()
window.mainloop()
