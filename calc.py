import tkinter as tk

def press(key):
    entry.insert(tk.END, key)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

root = tk.Tk()
root.title("Gift's Python Calculator")

entry = tk.Entry(root, width=25, font=('monospace', 18), bd=5, justify='right')
entry.grid(row=0, column=0, columnspan=4)

buttons = [
    ('7',1,0), ('8',1,1), ('9',1,2), ('/',1,3),
    ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3),
    ('1',3,0), ('2',3,1), ('3',3,2), ('-',3,3),
    ('0',4,0), ('.',4,1), ('=',4,2), ('+',4,3),
    ('Clear',5,0,4)
]

for (text, row, col, *span) in buttons:
    colspan = span[0] if span else 1
    action = lambda x=text: calculate() if x == '=' else clear() if x == 'Clear' else press(x)
    tk.Button(root, text=text, width=10, height=2, command=action).grid(row=row, column=col, columnspan=colspan)

root.mainloop()
