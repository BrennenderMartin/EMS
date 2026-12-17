from typing import Any, Tuple

from ems.data_loader import DataLoader
from ems.simulation import Simulator

from ems.data.data_config import (
    time_type,
    simulation_data_types,
    constant_data_types
)

import tkinter
#import tkinter.messagebox
import customtkinter as ctk
from datetime import (
    datetime,
    timedelta
)

ctk.set_appearance_mode("System")  # Modes: "System" (standard), "Dark", "Light"
ctk.set_default_color_theme("blue")  # Themes: "blue" (standard), "green", "dark-blue"

class OutputFrame(ctk.CTkFrame):
    def __init__(self, master, simulation, datatype, valueRange, steps):
        super().__init__(master)
        self.simulation = simulation
        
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

        self.slider.set(0)
        self.label_slider.configure(text=f"Choose the amount of {self.datatype} farms ({int(self.slider.get())}):")
        self.label.configure(text=f"{round(self.simulation.get_data_value(datapoint=self.getpoint))} MW")


    def getOutput(self, event=None):
        self.simulation.set_value(datapoint=self.setpoint, value=int(self.slider.get()))
        self.simulation.update_values()
        self.label_slider.configure(text=f"Choose the amount of {self.datatype} farms ({int(self.slider.get())}):")
        self.label.configure(text=f"{round(self.simulation.get_data_value(datapoint=self.getpoint))} MW")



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



class Header(ctk.CTkFrame):
    def __init__(self, master, simulation):
        super().__init__(master)
        self.simulation = simulation

        self.grid_columnconfigure(2, weight=1)


        self.label = ctk.CTkLabel(self, text=f"{self.simulation.curr_sim_date.strftime(r"%d. %B %Y")}")
        self.label.grid(
            row = 0,
            column = 0,
            columnspan = 3,
            padx = 20,
            pady = (20, 10), 
            sticky = "ew"
        )

        self.label_temp_head = ctk.CTkLabel(self, text=f"Temp.")
        self.label_temp_head.grid(
            row = 1,
            column = 0,
            padx = 20,
            pady = (20, 10), 
            sticky = "ew"
        )

        self.label_temp = ctk.CTkLabel(self, text=f"{round(self.simulation.curr_state_constants[constant_data_types.WEATHER_DATA][constant_data_types.TAVG])} °C")
        self.label_temp.grid(
            row = 2,
            column = 0,
            padx = 20,
            pady = (20, 10), 
            sticky = "ew"
        )

        self.label_sun_head = ctk.CTkLabel(self, text=f"Sonnenst.")
        self.label_sun_head.grid(
            row = 1,
            column = 1,
            padx = 20,
            pady = (20, 10), 
            sticky = "ew"
        )

        self.label_sun = ctk.CTkLabel(self, text=f"{round(self.simulation.curr_state_constants[constant_data_types.WEATHER_DATA][constant_data_types.SSUM], 1)} h")
        self.label_sun.grid(
            row = 2,
            column = 1,
            padx = 20,
            pady = (20, 10), 
            sticky = "ew"
        )

        self.label_wind_head = ctk.CTkLabel(self, text=f"Windgeschw.")
        self.label_wind_head.grid(
            row = 1,
            column = 2,
            padx = 20,
            pady = (20, 10), 
            sticky = "ew"
        )

        self.label_wind = ctk.CTkLabel(self, text=f"{round(self.simulation.curr_state_constants[constant_data_types.WEATHER_DATA][constant_data_types.WAVG])} km/h")
        self.label_wind.grid(
            row = 2,
            column = 2,
            padx = 20,
            pady = (20, 10), 
            sticky = "ew"
        )

        self.label_temp_head.configure(text=f"Temp.")
        self.label_temp.configure(text=f"{round(self.simulation.curr_state_constants[constant_data_types.WEATHER_DATA][constant_data_types.TAVG], 1)} °C")

        self.label_sun_head.configure(text=f"Sonnenst.")
        self.label_sun.configure(text=f"{round(self.simulation.curr_state_constants[constant_data_types.WEATHER_DATA][constant_data_types.SSUM], 1)} h")

        self.label_wind_head.configure(text=f"Windgeschw.")
        self.label_wind.configure(text=f"{round(self.simulation.curr_state_constants[constant_data_types.WEATHER_DATA][constant_data_types.WAVG], 1)} km/h")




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
        self.grid_columnconfigure(1, weight=1)

        self.header_frame = Header(self, self.simulation)
        self.header_frame.grid(
            row = 0,
            column = 0,
            columnspan = 2,
            padx = 20,
            pady = (20, 10), 
            sticky = "ew"
            )

        self.past_day_button = ctk.CTkButton(
            self, 
            text = "<- Back",
            command = self.retreat
        )
        self.past_day_button.grid(
            row = 1,
            column = 0,
            padx = 20,
            pady = (20, 10), 
            sticky = "ew"
        )

        self.next_day_button = ctk.CTkButton(
            self, 
            text = "Forward ->",
            command = self.advance
        )
        self.next_day_button.grid(
            row = 1,
            column = 1,
            padx = 20,
            pady = (20, 10), 
            sticky = "ew"
        )

        self.solar_frame = OutputFrame(self, self.simulation, "Solar", 500, 1)
        self.solar_frame.grid(
            row = 2,
            column = 0,
            columnspan = 2,
            padx = 20,
            pady = (20, 10), 
            sticky = "ew"
        )

        self.wind_frame = OutputFrame(self, self.simulation, "Wind",  100000, 100)
        self.wind_frame.grid(
            row = 3,
            column = 0, 
            columnspan = 2,
            padx = 20,
            pady = (20, 10), 
            sticky = "ew"
        )

    def retreat(self, event=None):
        self.simulation.advance(self.simulation.curr_sim_date - timedelta(1))
        self.header_frame.label.configure(text=f"{self.simulation.curr_sim_date.strftime(r"%d. %B %Y")}")
        try:
            self.header_frame.label_temp.configure(text=f"{round(self.simulation.curr_state_constants[constant_data_types.WEATHER_DATA][constant_data_types.TAVG], 1)} °C") # type: ignore

            self.header_frame.label_sun.configure(text=f"{round(self.simulation.curr_state_constants[constant_data_types.WEATHER_DATA][constant_data_types.SSUM], 1)} h") # type: ignore

            self.header_frame.label_wind.configure(text=f"{round(self.simulation.curr_state_constants[constant_data_types.WEATHER_DATA][constant_data_types.WAVG], 1)} km/h") # type: ignore
        except TypeError:
            self.header_frame.label_temp.configure(text=f"{self.simulation.curr_state_constants[constant_data_types.WEATHER_DATA][constant_data_types.TAVG]} °C")
            
            self.header_frame.label_sun.configure(text=f"{self.simulation.curr_state_constants[constant_data_types.WEATHER_DATA][constant_data_types.SSUM]} h")

            self.header_frame.label_wind.configure(text=f"{self.simulation.curr_state_constants[constant_data_types.WEATHER_DATA][constant_data_types.WAVG]} km/h")

        self.solar_frame.label.configure(text=f"{round(self.simulation.get_data_value(datapoint=self.solar_frame.getpoint))} MW")
        self.wind_frame.label.configure(text=f"{round(self.simulation.get_data_value(datapoint=self.wind_frame.getpoint))} MW")


    def advance(self, event=None):
        self.simulation.advance()
        self.header_frame.label.configure(text=f"{self.simulation.curr_sim_date.strftime(r"%d. %B %Y")}")
        try:
            self.header_frame.label_temp.configure(text=f"{round(self.simulation.curr_state_constants[constant_data_types.WEATHER_DATA][constant_data_types.TAVG], 1)} °C")

            self.header_frame.label_sun.configure(text=f"{round(self.simulation.curr_state_constants[constant_data_types.WEATHER_DATA][constant_data_types.SSUM], 1)} h") # type: ignore

            self.header_frame.label_wind.configure(text=f"{round(self.simulation.curr_state_constants[constant_data_types.WEATHER_DATA][constant_data_types.WAVG], 1)} km/h") # type: ignore
        except TypeError:
            self.header_frame.label_temp.configure(text=f"{self.simulation.curr_state_constants[constant_data_types.WEATHER_DATA][constant_data_types.TAVG]} °C")
            
            self.header_frame.label_sun.configure(text=f"{self.simulation.curr_state_constants[constant_data_types.WEATHER_DATA][constant_data_types.SSUM]} h")

            self.header_frame.label_wind.configure(text=f"{self.simulation.curr_state_constants[constant_data_types.WEATHER_DATA][constant_data_types.WAVG]} km/h")
        
        self.solar_frame.label.configure(text=f"{round(self.simulation.get_data_value(datapoint=self.solar_frame.getpoint))} MW")
        self.wind_frame.label.configure(text=f"{round(self.simulation.get_data_value(datapoint=self.wind_frame.getpoint))} MW")



if __name__ == "__main__":
    app = App()
    app.mainloop()