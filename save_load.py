from tkinter import ttk
from tkinter import *



def save():
    print('Saved')

def cancel():
    print('Cancelled')
    
def save_game():
    root = Tk()
    root.title("WTC_ Hogwarts Game")  
    mainframe = ttk.Frame(root, padding="3 3 12 12")
    mainframe.grid(column=0, row=0, sticky='N, W, E, S')
    root.columnconfigure(0, weight=1)
    root.rowconfigure(0, weight=1)

    meters = StringVar()
    ttk.Label(mainframe, text='Are you sure you want to save your game?').grid(column=2, row=2, sticky=E)

    ttk.Button(mainframe, text="Cancel", command=cancel).grid(column=3, row=3, sticky=W)
    ttk.Button(mainframe, text="Save", command=save).grid(column=5, row=3, sticky=E)
    root.mainloop()