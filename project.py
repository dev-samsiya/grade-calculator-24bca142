import tkinter
from tkinter import *

root=Tk()
root.title("Grade Calculator")
root.geometry ("500x400")

def calculation():
    english=int(englishentry.get())
    skills=int(analytical_skillentry.get())
    general=int(generalentry.get())
    total=(english+skills+general)
    Label(root,text=f"{total}",font="arial 15 bold").place(x=250,y=170)
    
    if total>= 250 and total<=300:
        grade = "A"
    elif total>=200:
        grade = "B"
    elif total>=150:
        grade = "C"
    elif total>=100:
        grade = "F"
    else:
        grade = "INVALID TOTAL"
        
    Label(root,text=f"{grade}",font="arial 15 bold",fg="blue").place(x=250,y=220)
    
sub1=Label(root,text="English:",font="arial 10").place(x=50,y=20)
sub2=Label(root,text="Analytical SKill:",font="arial 10").place(x=50,y=70)
sub3=Label(root,text="General Knowledge:",font="arial 10").place(x=50,y=120)  
total=Label(root,text="Total:",font="arial 10").place(x=50,y=170)
grade=Label(root,text="Grade:",font="arial 10").place(x=50,y=220)
    

englishvalue=StringVar()
analytical_skillvalue=StringVar()
generalvalue=StringVar()
    
englishentry=Entry(root,textvariable=englishvalue,font="arial 15",width=15)
analytical_skillentry=Entry(root,textvariable=analytical_skillvalue,font="arial 15",width=15)
generalentry=Entry(root,textvariable=generalvalue,font="arial 15",width=15)
    
englishentry.place(x=250,y=20)
analytical_skillentry.place(x=250,y=70)
generalentry.place(x=250,y=120)
    
Button(text="Calculate",font="arial 15",bg="white",bd=10,command=calculation).place(x=50,y=300)
Button(text="Exit",font="arial 15",bg="white",bd=10,width=8,command=root.quit).place(x=200,y=300)
    
root.mainloop()