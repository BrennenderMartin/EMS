from enum import Enum

class time_type(Enum):
    YEAR = "year"
    MONTH = "month"

class constant_data_types(Enum):
    OIL_DATA = "oil_data"
    WEATHER_DATA = "weather_data"
    ELECTRICITY_USAGE = "electricity usage"


    # STANDART TYPES
    DATE = "date"

    # FIELD TYPES
    TAVG = "tavg" # average temp
    SSUM = "ssum" # sun hours 
    WAVG = "wavg" # average wind
    PUSD = "pusd" # oil price in usd
    PUSAGE = "pusage"


class simulation_data_types(Enum):
    "The type of each possible data point in simulation"
    SOLAR_OUTPUT = "solar output"
    HECTARE_FOR_SOLAR = "solar hectare"
    HECTARE_FOR_WIND_TRUBINE = "wind turbine hectare"
    WIND_TURBINE_OUTPUT = "wind_turbine_output" 
    USED_HECTARE = "used hectare"
    MONEY = "money"

# data_type, path, date-format, seperator -> csv filename, data field type, collum name
csv_field_config: dict[tuple[constant_data_types, str], dict[tuple[str, str, str], dict[constant_data_types, str]]] = {
    (constant_data_types.WEATHER_DATA, "./src/ems/data/wetterdaten"): {
        ("City_Wetter_2012.csv", r"%d.%m.%Y", ";"): { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        ("City_Wetter_2013.csv", r"%d.%m.%Y", ";"): { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        ("City_Wetter_2014.csv", r"%d.%m.%Y", ";"): { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        ("City_Wetter_2015.csv", r"%d.%m.%Y", ";"): { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        ("City_Wetter_2016.csv", r"%d.%m.%Y", ";"): { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        ("City_Wetter_2017.csv", r"%d.%m.%Y", ";"): { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        ("City_Wetter_2018.csv", r"%d.%m.%Y", ";"): { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        ("City_Wetter_2019.csv", r"%d.%m.%Y", ";"): { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        ("City_Wetter_2020.csv", r"%d.%m.%Y", ";"): { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        ("City_Wetter_2021.csv", r"%d.%m.%Y", ";"): { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        ("City_Wetter_2022.csv", r"%d.%m.%Y", ";"): { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        ("City_Wetter_2023.csv", r"%d.%m.%Y", ";"): { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},
        ("City_Wetter_2024.csv", r"%d.%m.%Y", ";"): { constant_data_types.DATE: "Datum", constant_data_types.TAVG: "Tmit", constant_data_types.WAVG: "Wmit", constant_data_types.SSUM: "Sges"},

        ("dwd_00722_monthly_borken.csv", r"%Y-%m", ","): { constant_data_types.DATE: "year_month", constant_data_types.TAVG: "temp_C", constant_data_types.WAVG: "wind_speed_km_h"},
        ("dwd_00891_monthly_cuxhaven.csv", r"%Y-%m", ","): { constant_data_types.DATE: "year_month", constant_data_types.TAVG: "temp_C", constant_data_types.WAVG: "wind_speed_km_h", constant_data_types.SSUM: "sunshine_h_per_day"},
        ("dwd_02559_monthly_kempten.csv", r"%Y-%m", ","): { constant_data_types.DATE: "year_month", constant_data_types.TAVG: "temp_C", constant_data_types.WAVG: "wind_speed_km_h", constant_data_types.SSUM: "sunshine_h_per_day"},
        ("dwd_01691_monthly_göttingen.csv", r"%Y-%m", ","): { constant_data_types.DATE: "year_month", constant_data_types.TAVG: "temp_C", constant_data_types.WAVG: "wind_speed_km_h", constant_data_types.SSUM: "sunshine_h_per_day"},
    },
    (constant_data_types.OIL_DATA, "./src/ems/data/oil-prices"): {
        ("brent-daily.csv", r"%Y-%m-%d", ","): {constant_data_types.DATE: "Date", constant_data_types.PUSD: "Price"},
        ("wti-daily.csv", r"%Y-%m-%d", ","): {constant_data_types.DATE: "Date", constant_data_types.PUSD: "Price"}
    },
    (constant_data_types.ELECTRICITY_USAGE, "./src/ems/data/electricityUsage"): {
        ("Stromverbrauch_2015-2024.csv", r"%d.%m.%Y", ";"): {constant_data_types.DATE: "Datum von", constant_data_types.PUSAGE: "Netzlast [TWh]"}
    }
}