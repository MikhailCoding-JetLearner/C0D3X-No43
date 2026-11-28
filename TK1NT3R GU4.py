from tkinter import *
from tkinter.ttk import *
screen = Tk()
screen.geometry('500x250')
lable = Label(screen, text='Multiplication Table', font='georgia 50')
lable.grid(column=0, row=0)
lable2 = Label(screen, text='Multiplication Number', font='georgia 15')
lable2.grid(column=0, row=1)
SelectionValuesComboBox = IntVar()
ComboBox = Combobox(screen, textvariable=SelectionValuesComboBox)
ComboBox.grid(column=0, row=2)
emptylist = []
for i in range(100):
    emptylist.append(i)
ComboBox['values'] = emptylist
SelectionValuesRadialButton = IntVar()
RadioButton1 = Radiobutton(screen, text='12', value=12, variable=SelectionValuesRadialButton)
RadioButton2 = Radiobutton(screen, text='24', value=24, variable=SelectionValuesRadialButton)
RadioButton3 = Radiobutton(screen, text='36', value=36, variable=SelectionValuesRadialButton)
RadioButton1.grid(row=3, column=1)
RadioButton2.grid(row=4, column=1)
RadioButton3.grid(row=5, column=1)
screen.mainloop()