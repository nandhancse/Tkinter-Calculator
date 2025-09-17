from tkinter import*
def button_click(number):
    global eqn
    eqn = eqn + str(number)
    eqn_label.set(eqn)

def equals():
    global eqn
    try:
     total = str(eval(eqn))
     eqn_label.set(total)
     eqn = total
    except ZeroDivisionError:
        eqn_label.set('An error occurred')


def clear():
    global eqn
    eqn_label.set("")
    eqn = ""

window = Tk()
window.geometry("600x600")
window.title("My Calculator")

eqn =""
eqn_label=StringVar()
label = Label(window, textvariable=eqn_label,font=("Impact",20),bg="red",fg="Black",width=33,height=2)

label.pack()
frame = Frame(window)
frame.pack()
button1=Button(frame,text=1,height=4,width=9,font=35,
               command=lambda: button_click(1))
button1.grid(row=0,column=0)
button2=Button(frame,text=2,height=4,width=9,font=35,
               command=lambda: button_click(2))
button2.grid(row=0,column=1)


button3=Button(frame,text=3,height=4,width=9,font=35,
               command=lambda: button_click(3))
button3.grid(row=0,column=2)

button4=Button(frame,text=4,height=4,width=9,font=35,
               command=lambda: button_click(4))
button4.grid(row=1,column=0)

button5=Button(frame,text=5,height=4,width=9,font=35,
               command=lambda: button_click(5))
button5.grid(row=1,column=1)

button6=Button(frame,text=6,height=4,width=9,font=35,
               command=lambda: button_click(6))
button6.grid(row=1,column=2)



button7=Button(frame,text=7,height=4,width=9,font=35,
               command=lambda: button_click(7))
button7.grid(row=2,column=0)

button8=Button(frame,text=8,height=4,width=9,font=35,
               command=lambda: button_click(8))
button8.grid(row=2,column=1)

button9=Button(frame,text=9,height=4,width=9,font=35,
               command=lambda: button_click(9))
button9.grid(row=2,column=2)


button0=Button(frame,text=0,height=4,width=9,font=35,
               command=lambda: button_click(0))
button0.grid(row=3,column=0)

plus  =Button(frame,text='+',height=4,width=9,font=35,
               command=lambda: button_click('+'))
plus.grid(row=0,column=3)

minus=Button(frame,text='-',height=4,width=9,font=35,
               command=lambda: button_click('-'))
minus.grid(row=1,column=3)

mult=Button(frame,text='*',height=4,width=9,font=35,
               command=lambda: button_click('*'))
mult.grid(row=2,column=3)

div=Button(frame,text='/',height=4,width=9,font=35,
               command=lambda: button_click('/'))
div.grid(row=3,column=3)

equal=Button(frame,text='=',height=4,width=9,font=35,
               command=equals)
equal.grid(row=3,column=2)

decimal=Button(frame,text='.',height=4,width=9,font=35,
               command=lambda: button_click('.'))
decimal.grid(row=3,column=1)

clear=Button(window,text='Clear',height=4,width=12,font=35,
               command=clear)
clear.pack()
window.mainloop()