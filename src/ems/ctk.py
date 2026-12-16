from typing import Any, Tuple

from ems.data_loader import DataLoader
from ems.simulation import Simulator

from ems.data.data_config import (
    time_type,
    simulation_data_types
)

import tkinter
#import tkinter.messagebox
import customtkinter as ctk
from datetime import datetime

ctk.set_appearance_mode("System")  # Modes: "System" (standard), "Dark", "Light"
ctk.set_default_color_theme("blue")  # Themes: "blue" (standard), "green", "dark-blue"

class OutputFrame(ctk.CTkFrame):
    def __init__(self, master, datatype, valueRange, steps):
        super().__init__(master)
        self.dataloader = DataLoader(
            start_date={time_type.YEAR: 2012, time_type.MONTH: 1},
            end_date={time_type.YEAR: 2024, time_type.MONTH: 12}
        )
        self.dataloader.load_to_database()
        self.simulation = Simulator(dataloader_instance=self.dataloader)
        
        self.datatype = datatype
        if datatype == "Solar":
            self.setpoint = simulation_data_types.SOLAR_FARMS
            self.getpoint = simulation_data_types.SOLAR_OUTPUT
        elif datatype == "Wind":
            self.setpoint = simulation_data_types.WIND_TRUBINE_FARMS
            self.getpoint = simulation_data_types.WIND_TURBINE_OUTPUT
        else:
            self.setpoint = simulation_data_types.SOLAR_FARMS
            self.getpoint = simulation_data_types.SOLAR_OUTPUT


        self.grid_columnconfigure(0, weight=1)

        self.label_slider = ctk.CTkLabel(
            self, 
            text=f"Choose the amount of {self.datatype} farms (0):"
        )
        self.label_slider.grid(
            row = 1,
            column = 0,
            padx = 20,
            pady = (20, 10), 
            sticky = "ew"
        )
        
        self.slider = ctk.CTkSlider(
            self, 
            from_ = 0, 
            to = valueRange, 
            number_of_steps = valueRange / steps, 
            command = self.getOutput
        )
        self.slider.grid(
            row = 2,
            column = 0,
            padx = 20,
            pady = (20, 10), 
            sticky = "ew"
        )

        self.label = ctk.CTkLabel(
            self, 
            text=""
        )
        self.label.grid(
            row = 3,
            column = 0,
            padx = 20,
            pady = (10, 20), 
            sticky = "ew"
        )

        self.label_slider.configure(text=f"Choose the amount of {self.datatype} farms ({int(self.slider.get())}):")
        self.label.configure(text=f"{round(self.simulation.get_data_value(datapoint=self.getpoint))}")


    def getOutput(self, event=None):
        self.simulation.set_value(datapoint=self.setpoint, value=int(self.slider.get()))
        self.simulation.update_values()
        self.label_slider.configure(text=f"Choose the amount of {self.datatype} farms ({int(self.slider.get())}):")
        self.label.configure(text=f"{round(self.simulation.get_data_value(datapoint=self.getpoint))}")



class EntryFrame(ctk.CTkFrame):
    def __init__(self, master, simulation):
        super().__init__(master)
        
        self.simulation = simulation

        self.grid_columnconfigure(0, weight=1)

        self.year = ctk.CTkEntry(self, placeholder_text="Enter a year")
        self.year.grid(
            row = 0, 
            column = 0, 
            padx = 20, 
            pady = (20, 10), 
            sticky = "ew"
        )
        self.year.bind("<Return>", self.showData)

        self.month = ctk.CTkEntry(self, placeholder_text="Enter a month")
        self.month.grid(
            row = 1,
            column = 0,
            padx = 20,
            pady = (20, 10), 
            sticky = "ew"
        )
        self.month.bind("<Return>", self.showData)

        self.amount = ctk.CTkEntry(self, placeholder_text="Enter the amount of Solar Farms")
        self.amount.grid(
            row = 2,
            column = 0,
            padx = 20,
            pady = (20, 10), 
            sticky = "ew"
        )
        self.amount.bind("<Return>", self.showData)
        
        self.button = ctk.CTkButton(
            self, 
            text="Calculate output", 
            command=self.showData
        )
        self.button.grid(
            row = 3, 
            column = 0, 
            padx = 20, 
            pady = 10, 
            sticky = "ew"
        )
        
        self.label = ctk.CTkLabel(
            self, 
            text=""
        )
        self.label.grid(
            row = 4, 
            column = 0, 
            padx = 20, 
            pady = (10, 20)
        )


    def showData(self, event=None) -> None:
        year = self.year.get().strip()
        month = self.month.get().strip()
        amount = self.amount.get().strip()
        self.simulation.set_value(datapoint=simulation_data_types.SOLAR_FARMS, value=int(amount))
        self.simulation.advance(datetime(int(year), int(month), 1))
        
        if year and month and amount:
            self.label.configure(text=f"Output for {datetime.strptime(str(month), "%m").strftime("%B")} {year}: {self.simulation.get_data_value(datapoint=simulation_data_types.SOLAR_OUTPUT)}")
        else:
            self.label.configure(text=f"Somethings missing")
        return None



class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.dataloader = DataLoader(
            start_date={time_type.YEAR: 2012, time_type.MONTH: 1},
            end_date={time_type.YEAR: 2024, time_type.MONTH: 12}
        )
        self.dataloader.load_to_database()
        self.simulation = Simulator(dataloader_instance=self.dataloader)


        self.title("First Window for Solar output calculation")
        self.geometry("360x720")
        self.grid_columnconfigure(0, weight=1)

        self.entry_frame = EntryFrame(self, self.simulation)
        self.entry_frame.grid(
            row = 1,
            column = 0,
            padx = 20,
            pady = (20, 10), 
            sticky = "ew"
        )

        self.solar_frame = OutputFrame(self, "Solar", 500, 1)
        self.solar_frame.grid(
            row = 2,
            column = 0,
            padx = 20,
            pady = (20, 10), 
            sticky = "ew"
        )

        self.wind_frame = OutputFrame(self, "Wind",  100000, 100)
        self.wind_frame.grid(
            row = 3,
            column = 0,
            padx = 20,
            pady = (20, 10), 
            sticky = "ew"
        )


if __name__ == "__main__":
    app = App()
    app.mainloop()