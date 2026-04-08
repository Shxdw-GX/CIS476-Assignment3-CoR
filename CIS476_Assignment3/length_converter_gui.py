import tkinter as tk
from tkinter import ttk, messagebox

from mile_handler import MileHandler
from yard_handler import YardHandler
from foot_handler import FootHandler


class LengthConverterGUI:   #gui client for the length converter.

    def __init__(self):  #build the chain: mile -> yard -> foot
        self.chain = self.build_chain()

        # setting up the window
        self.root = tk.Tk()
        self.root.title("Length Converter")
        self.root.geometry("400x250")
        self.root.resizable(False, False)

        #input field (kilometers)
        self.input_field = tk.Entry(self.root, font=("Arial", 14), width=15)
        self.input_field.place(x=40, y=50)

        #kilometer label
        tk.Label(self.root, text="Kilometer", font=("Arial", 14)).place(x=220, y=52)

        #result field
        self.result_field = tk.Entry(self.root, font=("Arial", 14), width=15, state="readonly")
        self.result_field.place(x=40, y=110)

        #dropdown for the target unit
        self.unit_var = tk.StringVar(value="Mile")
        self.unit_dropdown = ttk.Combobox(
            self.root,
            textvariable=self.unit_var,
            values=["Mile", "Yard", "Foot"],
            state="readonly",
            font=("Arial", 14),
            width=10
        )
        self.unit_dropdown.place(x=220, y=110)

        #convert button
        self.convert_btn = tk.Button(
            self.root,
            text="Convert",
            font=("Arial", 12),
            command=self.convert_action
        )
        self.convert_btn.place(x=40, y=180)

    def build_chain(self):  #creates the three handlers and links them together.

        mile_handler = MileHandler()
        yard_handler = YardHandler()
        foot_handler = FootHandler()

        #link: mile -> yard -> foot
        mile_handler.set_next(yard_handler)
        yard_handler.set_next(foot_handler)

        return mile_handler  # return the head of the chain

    def convert_action(self):  #reads input, sends request through the chain, then displays result.

        try:
            kilometers = float(self.input_field.get().strip())
            target_unit = self.unit_var.get()

            #send the request through the chain
            result = self.chain.handle(kilometers, target_unit)

            # display the result
            self.result_field.config(state="normal")
            self.result_field.delete(0, tk.END)
            if result is not None:
                self.result_field.insert(0, f"{result:.5f}")
            else:
                self.result_field.insert(0, "Error")
            self.result_field.config(state="readonly")

        except ValueError:
            messagebox.showerror("Input Error", "please enter a valid number.")

    def run(self):  #starts the gui event loop`
        self.root.mainloop()


if __name__ == "__main__":
    app = LengthConverterGUI()
    app.run()