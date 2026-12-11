from enum import Enum

class time_type(Enum):
    YEAR = "year"
    MONTH = "month"

class constant_data_types(Enum):
    OIL_DATA = "oil_data"
    WEATHER_DATA = "weather_data"

    # STANDART TYPES
    DATE = "date"

    # FIELD TYPES
    TAVG = "tavg" # average temp
    SSUM = "ssum" # sun hours 
    WAVG = "wavg" # average wind
    PUSD = "pusd" # oil price in usd

    
class simulation_data_types(Enum):
    "The type of each possible data point in simulation"
    SOLAR_OUTPUT = "solar output"
    SOLAR_FARMS = "solar farms"
    WIND_TRUBINE_FARMS = "wind_trubine_farms"
    WIND_TURBINE_OUTPUT = "wind_turbine_output" 

# data_type, path, date-format, seperator -> csv filename, data field type, collum name
csv_field_config: dict[tuple[constant_data_types, str, str, str], dict[str, dict[constant_data_types, str]]] = {
    (constant_data_types.WEATHER_DATA, "./src/ems/data/wetterdaten", r"%d.%m.%Y", ";"): {
        "City_Wetter_2012.csv": { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        "City_Wetter_2013.csv": { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        "City_Wetter_2014.csv": { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        "City_Wetter_2015.csv": { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        "City_Wetter_2016.csv": { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        "City_Wetter_2017.csv": { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        "City_Wetter_2018.csv": { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        "City_Wetter_2019.csv": { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        "City_Wetter_2020.csv": { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        "City_Wetter_2021.csv": { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        "City_Wetter_2022.csv": { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        "City_Wetter_2023.csv": { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        "City_Wetter_2024.csv": { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},

        "Universität_Wetter_2012.csv": { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        "Universität_Wetter_2013.csv": { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        "Universität_Wetter_2014.csv": { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        "Universität_Wetter_2015.csv": { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        "Universität_Wetter_2016.csv": { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        "Universität_Wetter_2017.csv": { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        "Universität_Wetter_2018.csv": { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        "Universität_Wetter_2019.csv": { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        "Universität_Wetter_2020.csv": { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        "Universität_Wetter_2021.csv": { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        "Universität_Wetter_2022.csv": { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        "Universität_Wetter_2023.csv": { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        "Universität_Wetter_2024.csv": { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
    },
    (constant_data_types.OIL_DATA, "./src/ems/data/oil-prices", r"%Y-%m-%d", ","): {
        "brent-daily.csv": {constant_data_types.DATE: "Date", constant_data_types.PUSD: "Price"},
        "wti-daily.csv": {constant_data_types.DATE: "Date", constant_data_types.PUSD: "Price"}
    }
}