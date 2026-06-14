import tkinter as tk 

def button_click(char):
    display.config(state="normal")
    current_text = display.get()
    if char == 'C':
        display.delete(0, tk.END)
    elif char == '=':
        try:
            result = eval(current_text)
            display.delete(0, tk.END)
            display.insert(tk.END, str(result))
        except Exception:
            display.delete(0, tk.END)
            display.insert(tk.END, "Error")
    elif char == 'Backspace':
        if current_text == "Error":
            display.delete(0, tk.END)
        elif len(current_text) > 0:
            display.delete(len(current_text) - 1, tk.END)
    else:
        display.insert(tk.END, char)
    display.config(state="readonly")

def key_pressed(event):
    char = event.char
    keysym = event.keysym
    
    # Check for backspace/delete first (case-insensitive keysym and standard ASCII control characters)
    if keysym.lower() in ["backspace", "delete", "kp_delete"] or char in ["\x08", "\x7f"]:
        button_click("Backspace")
    elif char and char in "0123456789+-*/.=":
        if char == "=":
            button_click("=")
        else:
            button_click(char)
    elif keysym in ["Return", "KP_Enter"] or char in ["\r", "\n"]:
        button_click("=")
    elif keysym == "Escape" or (char and char.lower() == "c"):
        button_click("C")
        
    return "break"

ami_calculator = tk.Tk()
ami_calculator.title("Ami's Calculator")
ami_calculator.geometry("341x430")
ami_calculator.configure(bg="#2C3947")
ami_calculator.bind("<Key>", key_pressed)
display = tk.Entry(ami_calculator, width=16, font=("Ariel", 24), borderwidth=5, justify="right")
display.grid(row=0,column=0, columnspan=4, padx=10, pady=10, sticky="nsew")
display.config(state="readonly")

display.bind("<Key>", key_pressed)
display.focus_set()

button_layout = [
    ['1','2','3','/'],
    ['4','5','6','*'],
    ['7','8','9','-'],
    ['C','0','=','+']
]

for row_index, row in enumerate(button_layout):
    for col_index, text in enumerate(row):
        button = tk.Button(ami_calculator, text=text, padx=20, pady=20, font=("Ariel", 18), width=1, command=lambda t=text:button_click(t))
        button.grid(row=row_index + 1, column=col_index, sticky="nsew")



ami_calculator.mainloop()