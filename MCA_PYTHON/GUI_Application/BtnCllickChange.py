import tkinter as tk

class Calculator:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Calculator")
        self.root.geometry("250x300")

        # Display
        self.entry = tk.Entry(self.root, font=("Arial", 20), justify="right")
        self.entry.pack(fill="x", padx=10, pady=10)

        # Buttons
        buttons = [
            "7", "8", "9", "/",
            "4", "5", "6", "*",
            "1", "2", "3", "-",
            "C", "0", "=", "+"
        ]

        frame = tk.Frame(self.root)
        frame.pack()

        for i, b in enumerate(buttons):
            tk.Button(
                frame,
                text=b,
                font=("Arial", 14),
                width=5,
                command=lambda x=b: self.press(x)
            ).grid(row=i//4, column=i%4, padx=3, pady=3)

        self.root.mainloop()

    def press(self, key):
        if key == "=":
            try:
                result = eval(self.entry.get())
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, result)
            except:
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, "Error")

        elif key == "C":
            self.entry.delete(0, tk.END)

        else:
            self.entry.insert(tk.END, key)


# Run calculator
Calculator()
