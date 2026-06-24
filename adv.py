import tkinter as tk
from tkinter import messagebox
import math

class ScientificCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Scientific Calculator")
        self.root.geometry("400x550")

        # --- Menu Bar ---
        menubar = tk.Menu(root)
        root.config(menu=menubar)
        more_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="More", menu=more_menu)
        
        conversions = ["Length", "Area", "Volume", "Speed", "Weight", "Temperature", "Power", "Pressure"]
        for item in conversions:
            more_menu.add_command(label=item, command=lambda i=item: self.open_conversion(i))

        # --- Display ---
        self.display = tk.Entry(root, font=("Arial", 24), borderwidth=5, relief="flat", justify="right")
        self.display.grid(row=0, column=0, columnspan=4, padx=10, pady=20, sticky="nsew")

        # --- Buttons ---
        buttons = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            '0', '.', 'C', '+',
            '%', 'sin', 'cos', 'tan',
            'sqrt', 'log', '^', 'del', '='
        ]

        r, c = 1, 0
        for b in buttons:
            tk.Button(root, text=b, width=8, height=2, command=lambda x=b: self.on_click(x)).grid(row=r, column=c, padx=5, pady=5)
            c += 1
            if c > 3:
                c = 0
                r += 1

    def open_conversion(self, category):
        win = tk.Toplevel(self.root)
        win.title(f"{category} Converter")
        win.geometry("300x200")
        
        tk.Label(win, text=f"Enter {category} value:").pack(pady=5)
        entry = tk.Entry(win)
        entry.pack()
        
        def do_convert():
            try:
                v = float(entry.get())
                # Yahan hum Input Unit aur Output Unit dono clear likh rahe hain
                if category == "Temperature": res, out = (v * 9/5) + 32, "Fahrenheit (°F)"
                elif category == "Weight": res, out = v * 2.20462, "Pounds (lbs)"
                elif category == "Length": res, out = v * 0.393701, "Inches"
                elif category == "Area": res, out = v * 10.7639, "Square Feet"
                elif category == "Volume": res, out = v * 0.033814, "Fluid Ounces"
                elif category == "Speed": res, out = v * 0.621371, "Miles per hour (mph)"
                elif category == "Power": res, out = v * 1.34102, "Horsepower (hp)"
                elif category == "Pressure": res, out = v * 14.5038, "PSI (Pressure)"
                else: res, out = 0, ""
                
                messagebox.showinfo("Result", f"Input: {v}\nConverted: {res:.2f} {out}")
            except:
                messagebox.showerror("Error", "Invalid Input")
        
        tk.Button(win, text="Convert", command=do_convert).pack(pady=15)

    def on_click(self, char):
        try:
            if char == '=':
                res = eval(self.display.get())
                self.display.delete(0, tk.END)
                self.display.insert(tk.END, str(res))
            elif char == 'C': self.display.delete(0, tk.END)
            elif char == 'del': self.display.delete(len(self.display.get())-1, tk.END)
            elif char == '%': self.display.insert(tk.END, "/100")
            elif char in ['sin', 'cos', 'tan', 'sqrt', 'log']:
                v = float(self.display.get())
                if char == 'sin': res = math.sin(math.radians(v))
                elif char == 'cos': res = math.cos(math.radians(v))
                elif char == 'tan': res = math.tan(math.radians(v))
                elif char == 'sqrt': res = math.sqrt(v)
                elif char == 'log': res = math.log10(v)
                self.display.delete(0, tk.END)
                self.display.insert(tk.END, str(round(res, 4)))
            elif char == '^': self.display.insert(tk.END, '**')
            else: self.display.insert(tk.END, char)
        except Exception:
            self.display.delete(0, tk.END)
            self.display.insert(tk.END, "Error")

if __name__ == "__main__":
    root = tk.Tk()
    app = ScientificCalculator(root)
    root.mainloop()