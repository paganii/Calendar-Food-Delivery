from tkinter import *
import calendar

def showcalendar():
    screen = Tk()
    screen.config(background="darkblue")
    screen.title("Calendar")
    screen.geometry("500x500")
    value =int(userentry.get())
    content = calendar.calendar(value)
    print(content)
    displayer = Label(screen, text=content, font="Arial 15 bold")
    displayer.grid(row=5, column=1, padx=30, pady=30)
    
    screen.mainloop()
window = Tk()
window.title("Calendar")
window.geometry("500x600")
window.config(background="gray")

calendarr = Label(window, text="Calendar")
year = Label(window, text="Enter year")
userentry = Entry(window, text="Here")
#userentry.place(x=450, y=140)
submit = Button(window, text="Submit", command=showcalendar)
exitt = Button(window, text="Exit", command=exit)
calendarr.grid(row=0, column=2, padx=10, pady=10)
year.grid(row=1, column = 1, padx=30, pady = 30)
userentry.grid(row=1, column=2, padx=30, pady = 30)
submit.grid(row=3, column = 2, padx=30, pady=30)
exitt.grid(row=4, column = 2, padx=30, pady=30)

window.mainloop()