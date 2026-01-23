from tkinter import *
from PIL import Image, ImageTk

fen = Tk()

COTE_CASE =30

cache = Image.open('images/case_cache.png')
cache= cache.resize((COTE_CASE, COTE_CASE))
cache = ImageTk.PhotoImage(cache, master=fen)

mine = Image.open('images/case_bombe.png')
mine= mine.resize((COTE_CASE, COTE_CASE))
mine = ImageTk.PhotoImage(mine, master=fen)

zero = Image.open('images/case_0.png')
zero= zero.resize((COTE_CASE, COTE_CASE))
zero = ImageTk.PhotoImage(zero, master=fen)

un= Image.open('images/case_1.png')
un= un.resize((COTE_CASE, COTE_CASE))
un = ImageTk.PhotoImage(un, master=fen)


deux = Image.open('images/case_2.png')
deux = deux .resize((COTE_CASE, COTE_CASE))
deux  = ImageTk.PhotoImage(deux , master=fen)

trois = Image.open('images/case_3.png')
trois= trois.resize((COTE_CASE, COTE_CASE))
trois = ImageTk.PhotoImage(trois, master=fen)

quatre= Image.open('images/case_4.png')
quatre= quatre.resize((COTE_CASE, COTE_CASE))
quatre = ImageTk.PhotoImage(quatre, master=fen)

cinq = Image.open('images/case_5.png')
cinq= cinq.resize((COTE_CASE, COTE_CASE))
cinq = ImageTk.PhotoImage(cinq, master=fen)

six = Image.open('images/case_6.png')
six = six .resize((COTE_CASE, COTE_CASE))
six  = ImageTk.PhotoImage(six , master=fen)

sept = Image.open('images/case_7.png')
sept= sept.resize((COTE_CASE, COTE_CASE))
sept = ImageTk.PhotoImage(sept, master=fen)

huit = Image.open('images/case_8.png')
huit= huit.resize((COTE_CASE, COTE_CASE))
huit = ImageTk.PhotoImage(huit, master=fen)

drapeau= Image.open('images/case_drapeau.png')
drapeau= drapeau.resize((COTE_CASE, COTE_CASE))
drapeau = ImageTk.PhotoImage(drapeau, master=fen)

