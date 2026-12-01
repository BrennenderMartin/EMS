from ems.data.data_config import (
    time_type, 
    constant_data_types, 
    simulation_key_types,
    simulation_value_types
)
from ems.data_loader import DataLoader

class Simulator:
    def __init__(self, dataloader_instance: DataLoader):
        self.dataloader = dataloader_instance
        self.curr_sim_date: dict[time_type, int] = self.dataloader.start_date
        self.curr_state_constants: dict[constant_data_types, dict[constant_data_types, float | None]] = self.dataloader.get_data_for_date(self.curr_sim_date)
        self.data: dict[simulation_key_types, dict[simulation_value_types, float | int]] = {
            simulation_key_types.SOLAR: {
                simulation_value_types.SOLAR_FARMS: 0,
                simulation_value_types.SOLAR_OUTPUT: 0
            }
        }

    def calc_solar_output(self) -> float: 
        "Output in megawatt"
        if (simulation_value_types.SOLAR_FARMS not in self.data.get(simulation_key_types.SOLAR, {})
        or self.curr_state_constants[constant_data_types.WEATHER_DATA][constant_data_types.SSUM]): return 0
        
        return (325.000 * self.data[simulation_key_types.SOLAR][simulation_value_types.SOLAR_FARMS]) * (0.291 * self.curr_state_constants[constant_data_types.WEATHER_DATA][constant_data_types.SSUM]) # type: ignore because check if data point is not none beforehand