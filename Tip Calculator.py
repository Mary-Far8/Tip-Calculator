from tkinter import * 
from tkinter import messagebox

Tip_Calcul_App = Tk()

Tip_Calcul_App.title("Tip Calculator App")

Tip_Calcul_App.geometry("400x400")

Tip_Calcul_App.configure(bg="#593C00")

TCA_Label1 = Label(Tip_Calcul_App,
                  text = " Enter your bill amount ",
                  font = ('Arial',15,'bold'),
                  padx = 10,
                  pady = 10,
                  anchor="center",
                  bg="#593C00",
                  fg="white"
                  )

TCA_Label1.pack(padx=10,pady=(20, 0))

bill_amount = StringVar()
placeholder = "0.00"
bill_amount.set(placeholder)

bill_frame = Frame(Tip_Calcul_App,bg="white")
bill_frame.pack(pady=10)

dollar_label = Label(bill_frame,
                     text="$",
                     font= ('Arial',10,'bold'),
                     fg="#036603",
                     bg="white",
                     borderwidth=0
                     )
dollar_label.pack(side="left")



TCA_Label2 = Entry(bill_frame,
                   width = 6,
                   bg ="white",
                   fg="grey",
                   font=('Arial',10,'bold'),
                   textvariable= bill_amount,
                   borderwidth=0 
                   
                   )
TCA_Label2.pack(side="left")

def when_clicked_out(event):
    if bill_amount.get() == "":
        bill_amount.set(placeholder)
        event.widget.config(fg="grey")

def when_clicked_in(event):
    if bill_amount.get() == placeholder:
        bill_amount.set("")
        event.widget.config(fg="black")

TCA_Label2.bind("<FocusIn>", when_clicked_in)
TCA_Label2.bind("<FocusOut>", when_clicked_out)

TCA_Label3 = Label(Tip_Calcul_App,
                  text = " Choose a tip amount ",
                  font = ('Arial',13,'bold'),
                  padx = 10,
                  pady = 1,
                  anchor="center",
                  bg="black",
                  fg="white",
                  )
TCA_Label3.pack(pady=10) 


def tip_calc_10():
    try:
            bill_amount_variable = float(bill_amount.get())
    except:
            messagebox.showerror(title = "invalid input" , message="please enter a valid number")
            return

    tip_amount = (10 * float(bill_amount.get()))/100
    Total = float(bill_amount.get())+tip_amount
    messagebox.showinfo(message = f'your tip amount is ${tip_amount}\nand your total is ${Total}')

def tip_calc_15():
    try:
            bill_amount_variable = float(bill_amount.get())
    except:
            messagebox.showerror(title = "invalid input" , message="please enter a valid number")
            return
    
    bill_amount.get()
    tip_amount = (15 * float(bill_amount.get()))/100
    Total = float(bill_amount.get()) + tip_amount
    messagebox.showinfo(message = f'your tip amount is ${tip_amount}\nand your total is ${Total}')

def tip_calc_20():
    try:
            bill_amount_variable = float(bill_amount.get())
    except:
            messagebox.showerror(title = "invalid input" , message="please enter a valid number")
            return
    bill_amount.get()
    tip_amount = (20 * float(bill_amount.get()))/100
    Total = float(bill_amount.get())+ tip_amount 
    messagebox.showinfo(message = f"your tip amount is ${tip_amount}\nand your total is ${Total}") 


btn1 = Button(text="10%" ,
              font= ("Arial",10,"bold"),
              fg = "white",
              command = tip_calc_10,
              borderwidth=0,
              bg="#036603"
                )
btn2 = Button(text="15%",
              font= ("Arial",10,"bold"),
               fg = "white",
               command = tip_calc_15,
               borderwidth=0,
               bg="#036603"
                 )

btn3 = Button(text="20%",
              font= ("Arial",10,"bold"),
              fg = "white",
              command = tip_calc_20,
              borderwidth=0,
              bg="#036603"
              ) 



btn1.pack(pady=10)
btn2.pack(pady=10)
btn3.pack(pady=10)



Tip_Calcul_App.mainloop()

