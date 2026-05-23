import tkinter as tk

# window design
window = tk.Tk()
window.title("My First Calculator")
window.geometry("550x550")
window.config(background="#FFF0F0")
# frame
frame =tk.Frame(
window,
bg="white",
bd=10,
relief="solid"


)

# display screen
display = tk.Entry(
    window,
    font=("Arial", 28),
    bg="#7AE09E",
    fg="black",
    width=20,
    justify="right",
    state="readonly"
)

display.grid(
    row=0,
    column=0,
    columnspan=4,
    pady=20,
    ipady=15
)

# function to add values
def add_to_display(value):

    display.config(state="normal")

    display.insert(tk.END, value)

    display.config(state="readonly")


# number functions
def click7():
    add_to_display("7")

def click8():
    add_to_display("8")

def click9():
    add_to_display("9")

def click6():
    add_to_display("6")

def click5():
    add_to_display("5")

def click4():
    add_to_display("4")

def click3():
    add_to_display("3")

def click2():
    add_to_display("2")

def click1():
    add_to_display("1")

def click0():
    add_to_display("0")


# operator functions
def click_plus():
    add_to_display("+")

def click_minus():
    add_to_display("-")

def click_multiply():
    add_to_display("*")

def click_divide():
    add_to_display("/")


# calculate function
def calculate():

    expression = display.get()

    answer = eval(expression)

    display.config(state="normal")

    display.delete(0, tk.END)

    display.insert(tk.END, answer)

    display.config(state="readonly")


# clear function
def clear_display():

    display.config(state="normal")

    display.delete(0, tk.END)

    display.config(state="readonly")


# backspace function
def backspace():

    current_text = display.get()

    new_text = current_text[:-1]

    display.config(state="normal")

    display.delete(0, tk.END)

    display.insert(0, new_text)

    display.config(state="readonly")


# ROW 1
button7 = tk.Button(
    window,
    text="7",
    font=("Arial", 20),
    width=4,
    height=2,
    command=click7,
    relief="raised",
    bd=10
)
button7.grid(row=1, column=0, padx=5, pady=5)

button8 = tk.Button(
    window,
    text="8",
    font=("Arial", 20),
    width=4,
    height=2,
    command=click8,
    relief="raised",
    bd=10
)
button8.grid(row=1, column=1, padx=5, pady=5)

button9 = tk.Button(
    window,
    text="9",
    font=("Arial", 20),
    width=4,
    height=2,
    command=click9,
    relief="raised",
    bd=10
)
button9.grid(row=1, column=2, padx=5, pady=5)

button_plus = tk.Button(
    window,
    text="+",
    font=("Arial", 20),
    width=4,
    height=2,
    bg="orange",
    command=click_plus,
    relief="raised",
    bd=10
)
button_plus.grid(row=1, column=3, padx=5, pady=5)


# ROW 2
button4 = tk.Button(
    window,
    text="4",
    font=("Arial", 20),
    width=4,
    height=2,
    command=click4,
    relief="raised",
    bd=10
)
button4.grid(row=2, column=0, padx=5, pady=5)

button5 = tk.Button(
    window,
    text="5",
    font=("Arial", 20),
    width=4,
    height=2,
    command=click5,
    relief="raised",
    bd=10
)
button5.grid(row=2, column=1, padx=5, pady=5)

button6 = tk.Button(
    window,
    text="6",
    font=("Arial", 20),
    width=4,
    height=2,
    command=click6,
    relief="raised",
    bd=10
)
button6.grid(row=2, column=2, padx=5, pady=5)

button_minus = tk.Button(
    window,
    text="-",
    font=("Arial", 20),
    width=4,
    height=2,
    bg="orange",
    command=click_minus,
    relief="raised",
    bd=10
)
button_minus.grid(row=2, column=3, padx=5, pady=5)


# ROW 3
button1 = tk.Button(
    window,
    text="1",
    font=("Arial", 20),
    width=4,
    height=2,
    command=click1,
    relief="raised",
    bd=10
)
button1.grid(row=3, column=0, padx=5, pady=5)

button2 = tk.Button(
    window,
    text="2",
    font=("Arial", 20),
    width=4,
    height=2,
    command=click2,
    relief="raised",
    bd=10
)
button2.grid(row=3, column=1, padx=5, pady=5)

button3 = tk.Button(
    window,
    text="3",
    font=("Arial", 20),
    width=4,
    height=2,
    command=click3,relief="raised",
    bd=10
)
button3.grid(row=3, column=2, padx=5, pady=5)

button_multiply = tk.Button(
    window,
    text="×",
    font=("Arial", 20),
    width=4,
    height=2,
    bg="orange",
    command=click_multiply,
    relief="raised",
    bd=10
)
button_multiply.grid(row=3, column=3, padx=5, pady=5)


# ROW 4
button0 = tk.Button(
    window,
    text="0",
    font=("Arial", 20),
    width=4,
    height=2,
    command=click0,
    relief="raised",
    bd=10
)
button0.grid(row=4, column=0, padx=5, pady=5)

button_clear = tk.Button(
    window,
    text="C",
    font=("Arial", 20),
    width=4,
    height=2,
    bg="red",
    fg="white",
    command=clear_display,
    relief="raised",
    bd=10
)
button_clear.grid(row=4, column=1, padx=5, pady=5)

button_equal = tk.Button(
    window,
    text="=",
    font=("Arial", 20),
    width=4,
    height=2,
    bg="orange",
    command=calculate,
    relief="raised",
    bd=10
)
button_equal.grid(row=4, column=2, padx=5, pady=5)

button_divide = tk.Button(
    window,
    text="÷",
    font=("Arial", 20),
    width=4,
    height=2,
    bg="orange",
    command=click_divide,
    relief="raised",
    bd=10

)
button_divide.grid(row=4, column=3, padx=5, pady=5)
   

# backspace button
button_back = tk.Button(
    window,
    text=" ⌫",
    font=("Arial", 27),
    width=18,
    height=1,
    bg="red",
    fg="white",
    command=backspace,
    relief="raised",
    bd=5
)   

button_back.grid(
    row=5,
    column=0,
    columnspan=4,
    padx=5,
    pady=10,
 
 
)

window.mainloop()