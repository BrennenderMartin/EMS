from ems.data_loader import DataLoader
from ems.simulation import Simulator
from datetime import datetime

from ems.data.data_config import (
    time_type,
    simulation_data_types,
    constant_data_types
)
import customtkinter as ctk # type: ignore

if __name__ == "__main__":
    dataloader = DataLoader(
        start_date={time_type.YEAR: 2012, time_type.MONTH: 1},
        end_date={time_type.YEAR: 2024, time_type.MONTH: 12}
    )
    dataloader.load_to_database()
    simulation = Simulator(dataloader_instance=dataloader)
    simulation.set_value(datapoint=simulation_data_types.SOLAR_FARMS, value=100)
    simulation.set_value(datapoint=simulation_data_types.WIND_TRUBINE_FARMS, value=100000)

    simulation.advance(to_date=datetime(year=2025, month=5, day=1))
    print(simulation.curr_sim_date)
    print(simulation.curr_state_constants[constant_data_types.OIL_DATA][constant_data_types.PUSD])

        #ctk.run_showroom()