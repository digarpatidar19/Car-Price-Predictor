from tkinter import *
import mysql.connector
mydb=mysql.connector.connect(host="localhost",user="root",passwd="system123",database='k19lc')
import tkinter.messagebox as tmsg
from PIL import Image, ImageTk
import module2
import module3

def help():
    root2=Tk()
    root2.geometry('480x300')
    root2.resizable(0,0)
    Label(root2, text='FAQs and Information', font=('arial',15,'bold'),fg='white', bg='orange').pack()
    Label(root2, text='1. What is Car Estimation Program?\n This is a program to calculate price for used cars which is not exact but\n rather nearby approximation.\n\n2. What factors are considered for estimation?\n Distance travelled, time under car used, ownership type, Brand/Model,\n Mileage, etc are considered \n\n3. Is this Program gives exact price?\n No, this program gives you a range of estimation from fair to superb condition \nwhich can be determined by your observation.', justify=LEFT).place(x=20, y=40)
    root2.mainloop()


root=Tk()
root.geometry("760x400")
root.resizable(0,0)

top_text=Label(root, text='Analysis is Ecstatic',bg='gray15',font='calibri 10 bold',fg='white',width=90).pack(fill=X)

frame_1=Frame(root)
frame_1.pack()


canva0=Canvas(root,bg='gray85',height=400,width=140)
canva0.config(highlightcolor='gray20',highlightbackground='gray20',highlightthickness=1)
canva0.place(x=0,y=20)

img1 = Image.open("carvec.png").resize((90, 70), Image.ANTIALIAS)
photo1 = ImageTk.PhotoImage(img1)
def fraMe1():
    Label(frame_1, image=photo3).pack()
    Label(frame_1, text='Welcome',fg='white', bg='gray15',font='arial 20 bold', justify=LEFT).place(x=340,y=20)
    Label(frame_1, text='You can Estimate\nPrice of Used Car',fg='white', bg='gray15',font='arial 20 bold', justify=LEFT).place(x=300,y=300)
    Button(frame_1, text = 'Estimate', font='helvetica 12',bg='lightgray',image = photo4, compound = LEFT, width=120).place(x=400,y=180)
    Button(frame_1, text = 'New User',command=module3.signup,relief=FLAT, activebackground='gray80').place(x=640,y=20)
    Button(frame_1, text = 'Login',command=module3.log, relief=FLAT, activebackground='gray80' ).place(x=710,y=20)

img2=Image.open("PngItem_2096130.png").resize((60, 52), Image.ANTIALIAS)
photo2 = ImageTk.PhotoImage(img2)
Button(root, text = 'Estimate Price',command=module2.estimate, image = photo2, width=90, height=65).place(x=22,y=140)
Label(root, text=' Estimate Price ', font='times 10 ').place(x=30,y=212)

img3 = Image.open("Cybert.jpg").resize((780, 400), Image.ANTIALIAS)
photo3 = ImageTk.PhotoImage(img3)


img4=Image.open("pelogo.jpg").resize((40, 26), Image.ANTIALIAS)
photo4 = ImageTk.PhotoImage(img4)

Button(root, text = 'DashBoard', image = photo1, command=fraMe1).place(x=22,y=30)
Label(root, text='  DashBoard  ', font='times 10 ').place(x=32,y=108)

img = Image.open("PngItem_1450787.png").resize((50, 40), Image.ANTIALIAS)
ph = ImageTk.PhotoImage(img)
Button(root, text = 'Info',command=help, image = ph, width=90, height=60).place(x=22,y=240)
Label(root, text=' Help Info ', font='times 10 ').place(x=38,y=310)
def exit():
    root.destroy()

Button(root, text = 'Exit',command=exit,font='calibri 18').place(x=42,y=344,height=32)
fraMe1()

root.mainloop()
