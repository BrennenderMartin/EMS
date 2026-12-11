import tkinter
#import tkinter.messagebox
import customtkinter as ctk
from datetime import datetime

ctk.set_appearance_mode("System")  # Modes: "System" (standard), "Dark", "Light"
ctk.set_default_color_theme("blue")  # Themes: "blue" (standard), "green", "dark-blue"

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("First Window for Solar output calculation")
        self.geometry("360x280")
        self.grid_columnconfigure(0, weight=1)

        self.year = ctk.CTkEntry(self, placeholder_text="Enter a year")
        self.year.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="ew")
        self.year.bind("<Return>", self.showData)

        self.month = ctk.CTkEntry(self, placeholder_text="Enter a month")
        self.month.grid(row=1, column=0, padx=20, pady=(20, 10), sticky="ew")
        self.month.bind("<Return>", self.showData)

        self.amount = ctk.CTkEntry(self, placeholder_text="Enter the amount of Solar Farms")
        self.amount.grid(row=2, column=0, padx=20, pady=(20, 10), sticky="ew")
        self.amount.bind("<Return>", self.showData)

        self.button = ctk.CTkButton(self, text="Calculate output", command=self.showData)
        self.button.grid(row=3, column=0, padx=20, pady=10, sticky="ew")

        self.label = ctk.CTkLabel(self, text="")
        self.label.grid(row=4, column=0, padx=20, pady=(10, 20))

    def greet(self, event=None):
        name = self.year.get().strip()
        if name:
            self.label.configure(text=f"Hello, {name}!")
        else:
            self.label.configure(text="Please enter your name.")

    def showData(self, event=None) -> None:
        year = self.year.get().strip()
        month = self.month.get().strip()
        amount = self.amount.get().strip()
        if year and month and amount:
            self.label.configure(text=f"Output for {datetime.strptime(str(month), "%m").strftime("%B")} {year}: {amount}")
        else:
            self.label.configure(text=f"Somethings missing")
        return None

if __name__ == "__main__":
    app = App()
    app.mainloop()