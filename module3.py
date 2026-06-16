from tkinter import *
import mysql.connector
mydb=mysql.connector.connect(host="localhost",user="root",passwd="system123",database='k19lc')
import tkinter.messagebox as tmsg
def log():
    lf=Tk()
    lf.geometry("420x420")
    lf.resizable(0,0)

    def logsu():
        my_cursor=mydb.cursor()
        my_cursor.execute("select * from signup")
        signup_detail=my_cursor.fetchall()
        user=user_entry.get()
        pas=user_pass.get()
        for c in signup_detail:
            if user in c and pas in c:
                var=1
                break
            elif user=="" and pas=="":
                var="none"
            else:
                var=0 
        if var==1:
            tmsg.showinfo("login","Login Successfully")
            lf.destroy()
        elif var=="none":
            tmsg.showinfo("No Entry","Enter username and password")
        else:
            tmsg.showinfo("Wrong","Incorrect Username or Password")



    def signup():
        lf.destroy()
        sf=Tk()
        sf.geometry("420x420")
        sf.resizable(0,0)
        def signin():
            var1=0
            value1=user_entry1.get()
            value2=user_pass1.get()
            my_cursor=mydb.cursor()
            my_cursor.execute("select * from signup")
            signup_detail=my_cursor.fetchall()
            for c in signup_detail:
                if value1 in c and value2 in c:
                    var1=1
                    break
            if var1==1:

                tmsg.showinfo("Already Exist","Accound already Exist")
                sf.destroy()
            elif value1=='' and value2=='':
                tmsg.showinfo("input","Input something")
                
            else:   
                sql="insert into signup (username,password) values(%s,%s)"
                val=[(value1,value2)]
                my_cursor.executemany(sql,val)
                mydb.commit()
                tmsg.showinfo("Signup","Signup Successfully")
                sf.destroy()
        
        signup_title=Label(sf,text="Signup",font="Impact 35 bold",fg="#2f2641",bg='white').place(x=90,y=30)
        span1=Label(sf,text="Make your account",font="comicsansms 10 bold",fg="#d25d17",bg="white").place(x=95,y=100)
        name1= StringVar()
        password1=StringVar()

        username1=Label(sf,text="Set username..",font="comicsansms 15 bold",fg="#4d4d4d",bg="white").place(x=40,y=140)
        user_entry1=Entry(sf,textvariable=name,font=("times new roman ",15),bg="lightgray",relief=SUNKEN,borderwidth=6)
        user_entry1.place(x=45,y=173,width=350,height=35)

        password1=Label(sf,text="Set password..",font="comicsansms 15 bold",fg="#4d4d4d",bg="white").place(x=40,y=215)
        pass_span=Label(sf,text="(Must contain character combination)",font="comicsansms 8 bold",fg="#d25d17",bg="white").place(x=45,y=247)
        user_pass1=Entry(sf,textvariable=password,font=("times new roman",15),bg="lightgray",relief=SUNKEN,borderwidth=6)
        user_pass1.place(x=45,y=247,width=350,height=35)

        
        log_button1=Button(sf,cursor="hand2",command=signin,text="Signup",fg="white",bg="#d25d17",font=("times new roman",20),relief=GROOVE).place(x=80,y=290,height=40)

        sf.mainloop()

       

    login_title=Label(lf,text="Login",font="Impact 35 bold",fg="#2f2641",bg='white').place(x=90,y=30)
    span=Label(lf,text="Login to access",font="comicsansms 10 bold",fg="#d25d17",bg="white").place(x=95,y=100)
    name= StringVar()
    password=StringVar()

    username=Label(lf,text="Username..",font="comicsansms 15 bold",fg="#4d4d4d",bg="white").place(x=40,y=140)
    user_entry=Entry(lf,textvariable=name,font=("times new roman ",15),bg="lightgray",relief=SUNKEN,borderwidth=6)
    user_entry.place(x=45,y=173,width=350,height=35)

    password=Label(lf,text="Password..",font="comicsansms 15 bold",fg="#4d4d4d",bg="white").place(x=40,y=215)
    user_pass=Entry(lf,textvariable=password,show="*",font=("times new roman",15),bg="lightgray",relief=SUNKEN,borderwidth=6)
    user_pass.place(x=45,y=247,width=350,height=35)

    new_user=Button(lf,text="New User?",command=signup,cursor="hand2",bg="white",fg="#d25d17",font=("times new roman",12),relief=FLAT).place(x=230,y=287)
    log_button=Button(lf,cursor="hand2",text="Login",command=logsu,fg="white",bg="#d25d17",font=("times new roman",20),relief=GROOVE).place(x=80,y=290,height=40)


    lf.mainloop()

def signup():
    sf=Tk()
    sf.geometry("420x420")
    sf.resizable(0,0)

    def signin():
            var1=0
            value1=user_entry1.get()
            value2=user_pass1.get()
            my_cursor=mydb.cursor()
            my_cursor.execute("select * from signup")
            signup_detail=my_cursor.fetchall()
            for c in signup_detail:
                if value1 in c and value2 in c:
                    var1=1
                    break
            if var1==1:

                tmsg.showinfo("Already Exist","Accound already Exist")
                sf.destroy()
            elif value1=='' and value2=='':
                tmsg.showinfo("input","Input something")
                
            else:   
                sql="insert into signup (username,password) values(%s,%s)"
                val=[(value1,value2)]
                my_cursor.executemany(sql,val)
                mydb.commit()
                tmsg.showinfo("Signup","Signup Successfully")
                sf.destroy()

    
    signup_title=Label(sf,text="Signup",font="Impact 35 bold",fg="#2f2641",bg='white').place(x=90,y=30)
    span1=Label(sf,text="Make your account",font="comicsansms 10 bold",fg="#d25d17",bg="white").place(x=95,y=100)
    name1= StringVar()
    password1=StringVar()

    username1=Label(sf,text="Set username..",font="comicsansms 15 bold",fg="#4d4d4d",bg="white").place(x=40,y=140)
    user_entry1=Entry(sf,textvariable=name1,font=("times new roman ",15),bg="lightgray",relief=SUNKEN,borderwidth=6)
    user_entry1.place(x=45,y=173,width=350,height=35)

    password1=Label(sf,text="Set password..",font="comicsansms 15 bold",fg="#4d4d4d",bg="white").place(x=40,y=215)
    pass_span=Label(sf,text="(Must contain character combination)",font="comicsansms 8 bold",fg="#d25d17",bg="white").place(x=45,y=247)
    user_pass1=Entry(sf,textvariable=password1,font=("times new roman",15),bg="lightgray",relief=SUNKEN,borderwidth=6)
    user_pass1.place(x=45,y=247,width=350,height=35)

        
    log_button1=Button(sf,cursor="hand2",text="Signup",command=signin,fg="white",bg="#d25d17",font=("times new roman",20),relief=GROOVE).place(x=80,y=290,height=40)

    sf.mainloop()



