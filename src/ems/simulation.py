from ems.data.data_config import (
    time_type, 
    constant_data_types, 
    simulation_data_types
)
from ems.data_loader import DataLoader
from ems.utils import standardized_output
from collections.abc import Callable
from datetime import datetime, timedelta

type update_func = Callable[[], float | int]

class Simulator:
    def __init__(self, dataloader_instance: DataLoader):
        self.dataloader = dataloader_instance
        self.max_acre_land = 29_700_000
        self.curr_sim_date: datetime = datetime(year=self.dataloader.start_date[time_type.YEAR], month=self.dataloader.start_date[time_type.MONTH], day=1)
        self.func_to_update: dict[simulation_data_types, update_func] = {
            simulation_data_types.SOLAR_OUTPUT: self.calc_solar_output,
            simulation_data_types.WIND_TURBINE_OUTPUT: self.calc_wind_turbine_output
        }

        self.curr_state_constants: dict[constant_data_types, dict[constant_data_types, float | None]] = self.dataloader.get_data_for_date(self.curr_sim_date)
        self.data: dict[simulation_data_types, float | int] = {}

    def set_value(self, datapoint: simulation_data_types, value: int | float) -> bool:
        "type: type of datapoint group (fe. solar), datapoint: type of datapoint within group"
        self.data[datapoint] = value
        return True

    def get_data_value(self, datapoint: simulation_data_types) -> float | int:
        return self.data.get(datapoint, 0)

    @standardized_output
    def calc_solar_output(self) -> float: 
        "Output in gigawatt per hour"
        # Precheck if data points exist, if not return 0
        if not self.data.get(simulation_data_types.SOLAR_FARMS) or not self.curr_state_constants[constant_data_types.WEATHER_DATA][constant_data_types.SSUM]: return 0
        return ((325_000 * self.data[simulation_data_types.SOLAR_FARMS]) * (0.291 * self.curr_state_constants[constant_data_types.WEATHER_DATA][constant_data_types.SSUM])) / 1_000_000 # type: ignore because check if data point is not none beforehand

    @standardized_output
    def calc_wind_turbine_output(self) -> float: 
        "Output in megaawatt per hour"
        # Precheck if data points exist, if not return 0
        if not self.data.get(simulation_data_types.WIND_TRUBINE_FARMS) or not self.curr_state_constants[constant_data_types.WEATHER_DATA][constant_data_types.WAVG]: return 0
        wind_on_tubine: float = self.curr_state_constants[constant_data_types.WEATHER_DATA][constant_data_types.WAVG] * (100 / 10) ** 0.16 # type: ignore
        if wind_on_tubine < 11.0 or wind_on_tubine > 90.0: return 0.0
        
        return ((7 * self.data[simulation_data_types.WIND_TRUBINE_FARMS]) * min(2.5, 2.5 * ((wind_on_tubine - 11.0) / (43.0 - 11.0)) ** 3)) / 1_000 # type: ignore because check beforehand

    def update_values(self) -> bool:
        for value_to_update, update_func in self.func_to_update.items():
            self.set_value(datapoint=value_to_update, value=update_func())
        return True

    def advance(self, to_date: datetime | None = None) -> bool:
        if to_date: self.curr_sim_date = to_date
        else: 
            self.curr_sim_date = self.curr_sim_date + timedelta(days=1)

        self.curr_state_constants = self.dataloader.get_data_for_date(date=self.curr_sim_date)
        self.update_values()

        return True