from collections import defaultdict
from ems.database.crud import (
    add_oil_entry,
    add_weather_entry,

    get_oil_entry,
    get_weather_entry,

    oil_entry_exists,
    weather_entry_exists
)
from pandas import (
    DataFrame,
    read_csv,
    to_datetime,
    Series,
    to_numeric
)
from datetime import datetime
from dateutil.relativedelta import relativedelta

from ems.data.data_config import (
    constant_data_types,
    csv_field_config,
    time_type
)
from ems.utils import call_logger

class DataLoader:
    def __init__(self, start_date: dict[time_type, int], end_date: dict[time_type, int]) -> None:
        self.start_date = start_date
        self.end_date = end_date

    @call_logger
    def load_to_database(self) -> bool:
        print(f"{self.start_date[time_type.MONTH]}.{self.start_date[time_type.YEAR]} -> {self.end_date[time_type.MONTH]}.{self.end_date[time_type.YEAR]}", end=" ")
        curr_date = datetime(year=self.start_date[time_type.YEAR], month=self.start_date[time_type.MONTH], day=1)
        stats_count: int = 0
        while curr_date != datetime(year=self.end_date[time_type.YEAR], month=self.end_date[time_type.MONTH], day=1):

            #! Better readability
            # check if already exists, if yes, advance date and skip
            if (oil_entry_exists(timestamp={time_type.YEAR:curr_date.year, time_type.MONTH:curr_date.month}) and
                weather_entry_exists(timestamp={time_type.YEAR:curr_date.year, time_type.MONTH:curr_date.month})): curr_date = curr_date + relativedelta(months=1); continue
            
            extracted: dict[constant_data_types, dict[datetime, dict[constant_data_types, list[float]]]] = defaultdict(
                lambda: defaultdict(lambda: defaultdict(list))
            )
            for (data_type, path, time_format, sep), dataset in csv_field_config.items():
                for csv_dataset, field_data in dataset.items():
                    data: DataFrame = read_csv(f"{path}/{csv_dataset}", sep=sep)
                    data[field_data[constant_data_types.DATE]] = to_datetime(data[field_data[constant_data_types.DATE]], format=time_format)

                    sel_rows = data[
                        (data[field_data[constant_data_types.DATE]].dt.month == curr_date.month) & (data[field_data[constant_data_types.DATE]].dt.year == curr_date.year)
                    ]
                    if len(sel_rows) == 0: continue
                    stats_count += len(sel_rows)

                    match data_type:
                        case constant_data_types.WEATHER_DATA:
                            for weather_data_type in [constant_data_types.SSUM, constant_data_types.TAVG, constant_data_types.WAVG]:
                                values = sel_rows[field_data[weather_data_type]].astype(str).str.replace(",", ".", regex=False)
                                extracted[data_type][curr_date][weather_data_type].append(round(to_numeric(values, errors="coerce").mean(), 2))
                        case constant_data_types.OIL_DATA:
                            extracted[data_type][curr_date][constant_data_types.PUSD].append(round(sel_rows[field_data[constant_data_types.PUSD]].mean(), 2))

                        case _: pass

                match data_type:
                    case constant_data_types.WEATHER_DATA:
                        add_weather_entry(
                            timestamp={time_type.YEAR: curr_date.year, time_type.MONTH: curr_date.month},
                            wAvg=round(Series(extracted[constant_data_types.WEATHER_DATA][curr_date][constant_data_types.WAVG]).mean(), 2),
                            tAvg=round(Series(extracted[constant_data_types.WEATHER_DATA][curr_date][constant_data_types.TAVG]).mean(), 2),
                            sSum=round(Series(extracted[constant_data_types.WEATHER_DATA][curr_date][constant_data_types.SSUM]).mean(), 2)
                        )
                    case constant_data_types.OIL_DATA:
                        add_oil_entry(
                            timestamp={time_type.YEAR: curr_date.year, time_type.MONTH: curr_date.month},
                            pUSD=round(Series(extracted[constant_data_types.OIL_DATA][curr_date][constant_data_types.PUSD]).mean(), 2)
                        )
                    case _: pass

            curr_date = curr_date + relativedelta(months=1)
        print(f"finished with {stats_count} rows used")
        return True

    def get_data_for_date(self, date: dict[time_type, int]) -> dict[constant_data_types, dict[constant_data_types, float | None]]:
        oil_data, weather_data = get_oil_entry(date), get_weather_entry(date)
        return {
            constant_data_types.OIL_DATA: {
                constant_data_types.PUSD: oil_data.pUSD if oil_data else 0
            },
            constant_data_types.WEATHER_DATA: {
                constant_data_types.WAVG: weather_data.wAvg if weather_data else 0,
                constant_data_types.TAVG: weather_data.tAvg if weather_data else 0,
                constant_data_types.SSUM: weather_data.sSum if weather_data else 0
            }
        }


if __name__ == "__main__":
    dataloader = DataLoader(start_date={time_type.YEAR: 2015, time_type.MONTH: 1}, end_date={time_type.YEAR: 2024, time_type.MONTH: 12})
    dataloader.load_to_database()