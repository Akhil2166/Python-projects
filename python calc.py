import tkinter as tk
from tkinter import messagebox

root=tk.Tk()
root.title("calculator")
root.geometry("350x500")
root.config(bg="#1c1c1c")

expression=""

display=tk.Entry(root,font=("Arial",24),bg="#2b2b2b",fg="white",borderwidth=0,relief="flat",justify="left")
display.pack(padx=10,pady=20,fill="x")

btn_f=tk.Frame(root,bg="#1c1c1c")
btn_f.pack()

def press(num):
    global expression
    expression+=str(num)
    display.delete(0,tk.END)
    display.insert(tk.END,expression)

def clear():
    global expression
    expression=""
    display.delete(0,tk.END)

def delete_last():
    global expression
    expression = expression[:-1]

    display.delete(0,tk.END)
    display.insert(tk.END,expression)

def equal():
    global expression
    try:
        result =str(eval(expression))
        display.delete(0,tk.END)
        display.insert(tk.END,expression)
        expression=result

    except ZeroDivisionError:
        messagebox.showerror("error","division not allowed")
        clear()
    except Exception:
        messagebox.showerror("Error","invalid out put")
        clear()

def create_button(text, row, col,bg="#333333",fg="white",width=6,height=2,command=None):
    btn=tk.Button(btn_f,text=text,font=("Arial", 19),bg=bg,fg=fg,width=width,height=height,relief="flat",command=command)
    btn.grid(row=row,column=col,padx=5,pady=5)

buttons= [ ('C', 0, 0, "#ff5c5c", clear),
    ('DEL', 0, 1, "#ff9f43", delete_last),
    ('%', 0, 2, "#ff9f43", lambda: press('%')),
    ('/', 0, 3, "#ff9f43", lambda: press('/')),
    ('7', 1, 0, "#333333", lambda: press(7)),
    ('8', 1, 1, "#333333", lambda: press(8)),
    ('9', 1, 2, "#333333", lambda: press(9)),
    ('*', 1, 3, "#ff9f43", lambda: press('*')),
    ('4', 2, 0, "#333333", lambda: press(4)),
    ('5', 2, 1, "#333333", lambda: press(5)),
    ('6', 2, 2, "#333333", lambda: press(6)),
    ('-', 2, 3, "#ff9f43", lambda: press('-')),
    ('1', 3, 0, "#333333", lambda: press(1)),
    ('2', 3, 1, "#333333", lambda: press(2)),
    ('3', 3, 2, "#333333", lambda: press(3)),
    ('+', 3, 3, "#ff9f43", lambda: press('+')),
    ('0', 4, 0, "#333333", lambda: press(0)),
    ('.', 4, 1, "#333333", lambda: press('.')),
    ('=', 4, 2, "#ff9f43", equal),
]
    

for (text, row, col, color, cmd) in buttons:
    create_button(text, row, col, bg=color, command=cmd)

root.mainloop()
