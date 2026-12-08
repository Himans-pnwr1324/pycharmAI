import tkinter as tk


class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Calculator")
        self.root.geometry("300x400")
        self.root.resizable(0, 0)

        # Variable to store expression
        self.expression = ""
        self.input_text = tk.StringVar()

        # Create display frame
        display_frame = tk.Frame(root, height=100)
        display_frame.pack(expand=True, fill="both")

        # Display field
        self.display = tk.Entry(
            display_frame,
            textvariable=self.input_text,
            font=("Arial", 24, "bold"),
            bg="#f0f0f0",
            fg="#000",
            bd=0,
            justify="right",
            state="readonly"
        )
        self.display.pack(expand=True, fill="both", padx=10, pady=10)

        # Create button frame
        button_frame = tk.Frame(root)
        button_frame.pack(expand=True, fill="both", padx=10, pady=10)

        # Button layout
        buttons = [
            ['7', '8', '9', '/'],
            ['4', '5', '6', '*'],
            ['1', '2', '3', '-'],
            ['C', '0', '=', '+']
        ]

        # Create buttons
        for i, row in enumerate(buttons):
            for j, text in enumerate(row):
                # Configure button properties based on text
                bg_color = "#e0e0e0"
                fg_color = "#000"
                width = 5
                height = 2

                if text in ['/', '*', '-', '+', '=']:
                    bg_color = "#ff9500"
                    fg_color = "#fff"
                elif text == 'C':
                    bg_color = "#ff3b30"
                    fg_color = "#fff"

                # Create button
                btn = tk.Button(
                    button_frame,
                    text=text,
                    font=("Arial", 18),
                    bg=bg_color,
                    fg=fg_color,
                    bd=0,
                    width=width,
                    height=height,
                    command=lambda t=text: self.on_button_click(t)
                )
                btn.grid(row=i, column=j, padx=5, pady=5, sticky="nsew")

                # Configure grid weights
                button_frame.grid_columnconfigure(j, weight=1)
                button_frame.grid_rowconfigure(i, weight=1)

    def on_button_click(self, char):
        if char == 'C':
            self.expression = ""
            self.input_text.set("")
        elif char == '=':
            try:
                result = str(eval(self.expression))
                self.input_text.set(result)
                self.expression = result
            except:
                self.input_text.set("Error")
                self.expression = ""
        else:
            self.expression += str(char)
            self.input_text.set(self.expression)


# Create and run the calculator
root = tk.Tk()
calculator = Calculator(root)
root.mainloop()