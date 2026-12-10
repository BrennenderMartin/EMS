from ems.data.data_config import (
    time_type, 
    constant_data_types, 
    simulation_data_types
)
from ems.data_loader import DataLoader
from ems.utils import standardized_output, call_logger
from collections.abc import Callable

type update_func = Callable[[], float | int]

class Simulator:
    def __init__(self, dataloader_instance: DataLoader):
        self.dataloader = dataloader_instance
        self.curr_sim_date: dict[time_type, int] = self.dataloader.start_date
        self.func_to_update: dict[simulation_data_types, update_func] = {
            simulation_data_types.SOLAR_OUTPUT: self.calc_solar_output,
        }

        self.curr_state_constants: dict[constant_data_types, dict[constant_data_types, float | None]] = self.dataloader.get_data_for_date(self.curr_sim_date)
        self.data: dict[simulation_data_types, float | int] = {}

    @call_logger
    def set_value(self, datapoint: simulation_data_types, value: int | float) -> bool:
        "type: type of datapoint group (fe. solar), datapoint: type of datapoint within group"
        self.data[datapoint] = value
        return True

    @standardized_output
    @call_logger
    def calc_solar_output(self) -> float: 
        "Output in megawatt"
        # Precheck if data points exist, if not return 0
        if not self.data.get(simulation_data_types.SOLAR_FARMS) or not self.curr_state_constants[constant_data_types.WEATHER_DATA][constant_data_types.SSUM]: return 0
        return (325.000 * self.data[simulation_data_types.SOLAR_FARMS]) * (0.291 * self.curr_state_constants[constant_data_types.WEATHER_DATA][constant_data_types.SSUM]) # type: ignore because check if data point is not none beforehand

    def update(self) -> bool:
        for value_to_update, update_func in self.func_to_update.items():
            self.set_value(datapoint=value_to_update, value=update_func())

        return True