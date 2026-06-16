from tkinter import *
def help():
    root2=Tk()
    root2.geometry('480x300')
    Label(root2, text='FAQs and Information', font=('arial',15,'bold'),fg='white', bg='orange').pack()
    Label(root2, text='1. What is Car Estimation Program?\n This is a program to calculate price for used cars which is not exact but\n rather nearby approximation.\n\n2. What factors are considered for estimation?\n Distance travelled, time under car used, ownership type, Brand/Model,\n Mileage, etc are considered \n\n3. Is this Program gives exact price?\n No, this program gives you a range of estimation from fair to superb condition \nwhich can be determined by your observation.', justify=LEFT).place(x=20, y=40)
    root2.mainloop()
