from tkinter import *
import mysql.connector
mydb=mysql.connector.connect(host="localhost",user="root",passwd="system123",database='k19lc')
import tkinter.messagebox as tmsg
from PIL import Image,ImageTk
def estimate():
    root1 = Tk()
    root1.geometry("800x650")
    root1.resizable(0,0)
    #function getval
    def getval():
        root1.destroy()
        f2=Tk()
        f2.geometry("640x400")
        f2.resizable(0,0)
        brandv=brvalue.get()
        cyear=tkvarq.get()
        owval=ownvar.get()
        aprice=csvalue.get()
        milage=milvalue.get()
        d_travel=kmvalue.get()
        year=2020
        rate=0
        ydiff=year-cyear
        if owval=='2nd':
            if year-cyear==2:
                rate+=6
            elif year-cyear>2:
                rate+=6+3*(ydiff-2)
            elif ydiff==1:
                rate+=4
        
            if d_travel//30000>=1:
                rate+=10
            for i in range(1,d_travel//30000):
                rate+=10/(2*i)
        
            
        else:
            if year-cyear==2:
                rate+=9
            elif year-cyear>2:
                rate+=9+4*(ydiff-2)
            elif ydiff==1:
                rate+=6
            
            if d_travel//30000>=1:
                rate+=13
            for i in range(1,d_travel//30000):
                rate+=13/(2*(i))
           
        print(owval)
        mprice=aprice-(aprice*(rate/100))
        my_cursor=mydb.cursor()
        sql="insert into carprice(brand,carprice,owner,distance,year,estimateprice) values(%s,%s,%s,%s,%s,%s)"
        val=[(brandv,aprice,owval,d_travel,cyear,mprice)]
        my_cursor.executemany(sql,val)
        mydb.commit()
        fr=mprice-(mprice*25)/100
        Label(f2,text="BRAND OF CAR",font="calibri 12 bold",bg="Black",fg="white").place(x=100,y=20)
        Label(f2,text="Actual PRICE OF CAR",font="calibri 12 bold",bg="Black",fg="white").place(x=100,y=60)
        Label(f2,text="YEAR",font="calibri 12 bold",bg="Black",fg="white").place(x=100,y=100)
        Label(f2,text="DISTANCE TRAVELLED",font="calibri 12 bold",bg="Black",fg="white").place(x=100,y=140)

        Label(f2,text=brandv,font="calibri 12 bold",bg="Black",fg="white").place(x=360,y=20)
        Label(f2,text=str(aprice),font="calibri 12 bold",bg="Black",fg="white").place(x=360,y=60)
        Label(f2,text=str(cyear),font="calibri 12 bold",bg="Black",fg="white").place(x=360,y=100)
        Label(f2,text=str(d_travel),font="calibri 12 bold",bg="Black",fg="white").place(x=360,y=140)


        Label(f2,text="ESTIMATED PRICE  =  ",font="times 16 bold",bg="Black",fg="white").place(x=180,y=200)
        Label(f2,text=str(mprice),font="times 16 ",bg="Black",fg="white").place(x=420,y=200)
        Label(f2,text="CONDITION",font="calibri 12 bold",bg="Black",fg="white").place(x=2,y=265)
        Label(f2,text="Range of ",font="calibri 12 bold",bg="Black",fg="white").place(x=2,y=310)
        Label(f2,text="Price",font="calibri 12 bold",bg="black",fg="white").place(x=10,y=340)
        Label(f2,text="Fair               -----------                         Good              -----------                    Superb"
              ,font="comisansna 10 bold",bg="black",fg="white").place(x=100,y=265)
        myslider1=Scale(f2,from_=fr,to=mprice,orient=HORIZONTAL,tickinterval=aprice-((fr+aprice)//2),length=500,
                        sliderlength=40,width=30,font="lucida 10 bold",fg="black",activebackground="white",bd=4,
                       relief=SUNKEN,troughcolor='skyblue')
        myslider1.set((fr+aprice)//2)
        myslider1.place(x=100,y=300)

        f2['bg']='black'
        
        f2.mainloop()


    # List of Brands
    f = open("records.txt", "r")
    data = f.read()
    lstb = data.split(",")
    #label
    detail=Label(root1,text="Fill The Information of Car",font="times 16 bold",bg="purple4",fg="white").place(x=320,y=40)

    # Brand Menu
    brand = Label(root1, text="Select Brand", font="times 14 bold",bg="black",fg="white")
    brand.place(x=100, y=100)
    brvalue = StringVar(root1)
    brvalue.set("Brand")
    yr_menu = OptionMenu(root1, brvalue, *lstb)
    yr_menu.place(x=430,y=100)

    # Fuel Menu
    fuel = Label(root1, text = "Select Fuel Type", font = "times 14 bold",bg="black",fg="white")
    fuel.place(x=100,y=180)
    c1 = Checkbutton(root1, text = "Petrol", font = "Times 12", variable =StringVar()).place(x=360,y=180)
    c2 = Checkbutton(root1, text = "Diesel",font = "Times 12", variable =StringVar()).place(x=480,y=180)
    c3 = Checkbutton(root1, text = "CNG", font = "Times 12",variable = StringVar()).place(x=570,y=180)
    c4 = Checkbutton(root1, text = "Electric", font = "Times 12",variable = StringVar()).place(x=670,y=180)

    # Ownership

    Label(root1, text="Select Ownership", font = "times 14 bold",bg="black",fg="white").place(x=100,y=240)
    own = ["2nd","3rd"]
    ownvar = StringVar(root1)
    ownvar.set("Owner")
    own_menu = OptionMenu(root1, ownvar, *own)
    own_menu.place(x=360,y=240)

    
    
    
    # Distance Travelled
    km = Label(root1, text="Distance Travelled", font= "times 14 bold",bg="black",fg="white")
    km.place(x=100,y=300)
    kmvalue = IntVar(root1)
    kmentry = Entry(root1, textvariable=kmvalue, font = "lucida 14")
    kmentry.place(x=360,y=300)

    # Year
    year = Label(root1, text="Select Year", font="times 14 bold",bg="black",fg="white")
    year.place(x=100,y=370)
    years = [i for i in range(2000, 2021)]
    tkvarq = IntVar(root1)
    tkvarq.set("Years")
    year_menu = OptionMenu(root1, tkvarq, *years)
    year_menu.place(x=430,y=360)

    # Actual price of Car
    price = Label(root1, text="Input Price", font="times 14 bold",bg="black",fg="white")
    price.place(x=100,y=450)
    cost = Label(root1, text="Car purchased in price", font = "Times 14")
    cost.place(x=375,y=420)
    csvalue = IntVar(root1)
    csentry = Entry(root1, textvariable=csvalue, font = "lucida 14")
    csentry.place(x=360,y=450)

    # Mileage
    mi = Label(root1, text="Input Mileage", font="times 14 bold",bg="black",fg="white")
    mi.place(x=100,y=530)
    mil = Label(root1, text="Current Mileage of car", font = "Times 14")
    mil.place(x=375,y=500)
    milvalue = IntVar(root1)
    milentry = Entry(root1, textvariable=milvalue, font = "lucida 14")
    milentry.place(x=360,y=530)

    #button and packing and assigning command
    b=Button(root1,text="Submit", font = "lucida 14",command=getval).place(x=430,y=600)


    root1['bg']='ghost white'
    #  rot.configure(background = "grey")
    root1.mainloop()
