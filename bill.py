from tkinter import *
import random

class Bill_App:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1350x700+0+0")
        self.root.title("Grocery Billing System")
        bg_color = "green"
        fg_color = "white"
        lbl_color = "white"

        # ============================ Variables ============================ #
        self.cus_name = StringVar()
        self.c_phone = StringVar()
        self.c_bill_no = StringVar()
        x = random.randint(1000, 9999)
        self.c_bill_no.set(str(x))

        # Food Variables
        self.bread = IntVar()
        self.candy = IntVar()
        self.hamburger = IntVar()
        self.hotdog = IntVar()
        self.sandwich = IntVar()

        # Grocery Variables
        self.rice = IntVar()
        self.food_oil = IntVar()
        self.salt = IntVar()
        self.wheat = IntVar()
        self.sugar = IntVar()

        # Others Variables
        self.gatorade = IntVar()
        self.coke = IntVar() # Fixed from 'cock'
        self.juice = IntVar()
        self.waffer = IntVar()
        self.biscuits = IntVar()

        # Total Price & Tax Variables
        self.total_food = StringVar()
        self.total_grocery = StringVar()
        self.total_other = StringVar()
        self.tax_cos = StringVar()
        self.tax_groc = StringVar()
        self.tax_other = StringVar()

        # ============================ GUI Layout ============================ #
        title = Label(self.root, text="Grocery Billing System", bd=12, relief=GROOVE, bg=bg_color, fg=fg_color, font=("times new roman", 30, "bold"), pady=2).pack(fill=X)

        # ---------- Customer Details Frame ----------
        F1 = LabelFrame(self.root, text="Customer Details", font=("times new roman", 15, "bold"), fg="gold", bg=bg_color, relief=GROOVE, bd=10)
        F1.place(x=0, y=80, relwidth=1)

        Label(F1, text="Customer Name", bg=bg_color, fg=fg_color, font=("times new roman", 15, "bold")).grid(row=0, column=0, padx=20, pady=5)
        Entry(F1, width=15, textvariable=self.cus_name, font="arial 15", bd=7, relief=GROOVE).grid(row=0, column=1, pady=5, padx=10)

        Label(F1, text="Phone No.", bg=bg_color, fg=fg_color, font=("times new roman", 15, "bold")).grid(row=0, column=2, padx=20, pady=5)
        Entry(F1, width=15, textvariable=self.c_phone, font="arial 15", bd=7, relief=GROOVE).grid(row=0, column=3, pady=5, padx=10)

        Label(F1, text="Bill No.", bg=bg_color, fg=fg_color, font=("times new roman", 15, "bold")).grid(row=0, column=4, padx=20, pady=5)
        Entry(F1, width=15, textvariable=self.c_bill_no, font="arial 15", bd=7, relief=GROOVE).grid(row=0, column=5, pady=5, padx=10)

        # ---------- Food Frame ----------
        F2 = LabelFrame(self.root, text="Food Items", font=("times new roman", 15, "bold"), fg="gold", bg=bg_color, relief=GROOVE, bd=10)
        F2.place(x=5, y=180, width=325, height=380)

        items = [("Bread", self.bread), ("Candy", self.candy), ("Hamburger", self.hamburger), ("Hotdog", self.hotdog), ("Sandwich", self.sandwich)]
        for i, (text, var) in enumerate(items):
            Label(F2, text=text, font=("times new roman", 16, "bold"), bg=bg_color, fg=lbl_color).grid(row=i, column=0, padx=10, pady=10, sticky="w")
            Entry(F2, width=10, textvariable=var, font=("times new roman", 16, "bold"), bd=5, relief=SUNKEN).grid(row=i, column=1, padx=10, pady=10)

        # ---------- Grocery Frame ----------
        F3 = LabelFrame(self.root, text="Grocery", font=("times new roman", 15, "bold"), fg="gold", bg=bg_color, relief=GROOVE, bd=10)
        F3.place(x=335, y=180, width=325, height=380)

        groc_items = [("Rice", self.rice), ("Food Oil", self.food_oil), ("Salt", self.salt), ("Wheat", self.wheat), ("Sugar", self.sugar)]
        for i, (text, var) in enumerate(groc_items):
            Label(F3, text=text, font=("times new roman", 16, "bold"), bg=bg_color, fg=lbl_color).grid(row=i, column=0, padx=10, pady=10, sticky="w")
            Entry(F3, width=10, textvariable=var, font=("times new roman", 16, "bold"), bd=5, relief=SUNKEN).grid(row=i, column=1, padx=10, pady=10)

        # ---------- Others Frame ----------
        F4 = LabelFrame(self.root, text="Others", font=("times new roman", 15, "bold"), fg="gold", bg=bg_color, relief=GROOVE, bd=10)
        F4.place(x=665, y=180, width=325, height=380)

        oth_items = [("Gatorade", self.gatorade), ("Coke", self.coke), ("Juice", self.juice), ("Waffer", self.waffer), ("Biscuits", self.biscuits)]
        for i, (text, var) in enumerate(oth_items):
            Label(F4, text=text, font=("times new roman", 16, "bold"), bg=bg_color, fg=lbl_color).grid(row=i, column=0, padx=10, pady=10, sticky="w")
            Entry(F4, width=10, textvariable=var, font=("times new roman", 16, "bold"), bd=5, relief=SUNKEN).grid(row=i, column=1, padx=10, pady=10)

        # ---------- Bill Area ----------
        F5 = Frame(self.root, bd=10, relief=GROOVE)
        F5.place(x=995, y=180, width=350, height=380)
        Label(F5, text="Bill Area", font="arial 15 bold", bd=7, relief=GROOVE).pack(fill=X)
        scrol_y = Scrollbar(F5, orient=VERTICAL)
        self.txt = Text(F5, yscrollcommand=scrol_y.set)
        scrol_y.pack(side=RIGHT, fill=Y)
        scrol_y.config(command=self.txt.yview)
        self.txt.pack(fill=BOTH, expand=1)

        # ---------- Button Frame ----------
        F6 = LabelFrame(self.root, text="Bill Menu", font=("times new roman", 15, "bold"), fg="gold", bg=bg_color, relief=GROOVE, bd=10)
        F6.place(x=0, y=560, relwidth=1, height=140)

        # Labels & Entries for Totals and Taxes
        Label(F6, text="Total Food", bg=bg_color, fg=lbl_color, font=("times new roman", 14, "bold")).grid(row=0, column=0, padx=20, pady=1, sticky="w")
        Entry(F6, width=18, textvariable=self.total_food, font="arial 10 bold", bd=7, relief=SUNKEN).grid(row=0, column=1, padx=10, pady=1)

        Label(F6, text="Total Grocery", bg=bg_color, fg=lbl_color, font=("times new roman", 14, "bold")).grid(row=1, column=0, padx=20, pady=1, sticky="w")
        Entry(F6, width=18, textvariable=self.total_grocery, font="arial 10 bold", bd=7, relief=SUNKEN).grid(row=1, column=1, padx=10, pady=1)

        Label(F6, text="Food Tax", bg=bg_color, fg=lbl_color, font=("times new roman", 14, "bold")).grid(row=0, column=2, padx=20, pady=1, sticky="w")
        Entry(F6, width=18, textvariable=self.tax_cos, font="arial 10 bold", bd=7, relief=SUNKEN).grid(row=0, column=3, padx=10, pady=1)

        Label(F6, text="Grocery Tax", bg=bg_color, fg=lbl_color, font=("times new roman", 14, "bold")).grid(row=1, column=2, padx=20, pady=1, sticky="w")
        Entry(F6, width=18, textvariable=self.tax_groc, font="arial 10 bold", bd=7, relief=SUNKEN).grid(row=1, column=3, padx=10, pady=1)

        # Buttons
        btn_F = Frame(F6, bd=7, relief=GROOVE)
        btn_F.place(x=740, width=590, height=100)

        Button(btn_F, text="Total", bg="cadetblue", fg="white", bd=5, pady=15, width=10, font="arial 15 bold", command=self.total).grid(row=0, column=0, padx=5, pady=5)
        Button(btn_F, text="Generate Bill", bg="cadetblue", fg="white", bd=5, pady=15, width=12, font="arial 15 bold", command=self.bill_area).grid(row=0, column=1, padx=5, pady=5)
        Button(btn_F, text="Clear", bg="cadetblue", fg="white", bd=5, pady=15, width=10, font="arial 15 bold", command=self.clear_data).grid(row=0, column=2, padx=5, pady=5)
        Button(btn_F, text="Exit", bg="cadetblue", fg="white", bd=5, pady=15, width=10, font="arial 15 bold", command=self.exit_app).grid(row=0, column=3, padx=5, pady=5)
        self.welcome_bill()

    def total(self):
        self.f_p = self.bread.get()*1 + self.candy.get()*3 + self.hamburger.get()*8 + self.hotdog.get()*6 + self.sandwich.get()*4
        self.total_food.set("$ " + str(self.f_p))
        self.f_tax = round(self.f_p * 0.05, 2)
        self.tax_cos.set("$ " + str(self.f_tax))

        self.g_p = self.rice.get()*3 + self.food_oil.get()*5 + self.salt.get()*1 + self.wheat.get()*1 + self.sugar.get()*2
        self.total_grocery.set("$ " + str(self.g_p))
        self.g_tax = round(self.g_p * 0.05, 2)
        self.tax_groc.set("$ " + str(self.g_tax))

        self.o_p = self.gatorade.get()*4 + self.coke.get()*2 + self.juice.get()*2 + self.waffer.get()*2 + self.biscuits.get()*2
        self.total_other.set("$ " + str(self.o_p))
        self.o_tax = round(self.o_p * 0.05, 2)
        self.tax_other.set("$ " + str(self.o_tax))

        self.Total_bill = float(self.f_p + self.g_p + self.o_p + self.f_tax + self.g_tax + self.o_tax)

    def welcome_bill(self):
        self.txt.delete('1.0', END)
        self.txt.insert(END, "\tWelcome To Retail Shop\n")
        self.txt.insert(END, f"\n Bill Number : {self.c_bill_no.get()}")
        self.txt.insert(END, f"\n Customer Name : {self.cus_name.get()}")
        self.txt.insert(END, f"\n Phone Number : {self.c_phone.get()}")
        self.txt.insert(END, f"\n ===================================")
        self.txt.insert(END, f"\n Products\t\tQTY\tPrice")
        self.txt.insert(END, f"\n ===================================")

    def bill_area(self):
        if self.cus_name.get() == "" or self.c_phone.get() == "":
            return # Basic validation
        self.total()
        self.welcome_bill()
        # Adding items to bill area logic
        items_list = [
            ("Bread", self.bread, 1), ("Candy", self.candy, 3), ("Hamburger", self.hamburger, 8),
            ("Hotdog", self.hotdog, 6), ("Sandwich", self.sandwich, 4), ("Rice", self.rice, 3),
            ("Food Oil", self.food_oil, 5), ("Salt", self.salt, 1), ("Wheat", self.wheat, 1),
            ("Sugar", self.sugar, 2), ("Gatorade", self.gatorade, 4), ("Coke", self.coke, 2),
            ("Juice", self.juice, 2), ("Waffer", self.waffer, 2), ("Biscuits", self.biscuits, 2)
        ]
        for name, var, price in items_list:
            if var.get() != 0:
                self.txt.insert(END, f"\n {name}\t\t{var.get()}\t{var.get()*price}")

        self.txt.insert(END, f"\n -----------------------------------")
        if self.tax_cos.get() != "$ 0.0":
            self.txt.insert(END, f"\n Food Tax\t\t\t{self.tax_cos.get()}")
        if self.tax_groc.get() != "$ 0.0":
            self.txt.insert(END, f"\n Grocery Tax\t\t\t{self.tax_groc.get()}")
        self.txt.insert(END, f"\n Total Bill : \t\t\t$ {str(self.Total_bill)}")

    def clear_data(self):
        self.txt.delete('1.0', END)
        self.welcome_bill()

    def exit_app(self):
        self.root.destroy()

root = Tk()
obj = Bill_App(root)
root.mainloop()