import tkinter

# tkinter._test()
# Dummy text to
from tkinter import Tk
from tkinter import ttk
from tkinter import *

# creating as object
# Title and Button
root=Tk()
'''
root.title("First GUI using Python")
ttk.Button(root,text="Hello Shivansh").grid()
root.mainloop()
'''
# create a Frame
frame=Frame(root)
labelText=StringVar()
label=Label(frame,textvariable=labelText)
button=Button(frame,text="Hey i am shivansh")
