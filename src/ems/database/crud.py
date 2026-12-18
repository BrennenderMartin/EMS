from ems.database.struct import (
    build,
    OilData,
    WeatherData,
    ElectricityUsage
)
from ems.data.data_config import (
    time_type
)

from datetime import datetime

db = build()


def weather_entry_exists(timestamp: dict[time_type, int]) -> bool:
    return WeatherData.select().where((WeatherData.timestamp.year == timestamp[time_type.YEAR]) & (WeatherData.timestamp.month == timestamp[time_type.MONTH])).exists() # type: ignore

def electricity_usage_entry_exists(timestamp: dict[time_type, int]) -> bool:
    return ElectricityUsage.select().where((ElectricityUsage.timestamp.year == timestamp[time_type.YEAR]) & (ElectricityUsage.timestamp.month == timestamp[time_type.MONTH])).exists() # type: ignore

def oil_entry_exists(timestamp: dict[time_type, int]) -> bool:
    return OilData.select().where((OilData.timestamp.year == timestamp[time_type.YEAR]) & (OilData.timestamp.month == timestamp[time_type.MONTH])).exists() # type: ignore

def add_weather_entry(timestamp: dict[time_type, int], tAvg: float, sSum: float, wAvg: float) -> WeatherData | None:
    if weather_entry_exists(timestamp=timestamp):
        return None
    return WeatherData.create( # type: ignore
        timestamp=datetime(year=timestamp[time_type.YEAR], month=timestamp[time_type.MONTH], day=1),
        entry=WeatherData.select().count() + 1, # type: ignore
        tAvg=tAvg,
        sSum=sSum,
        wAvg=wAvg
    )

def add_electricity_usage_entry(timestamp: dict[time_type, int], pusage: float) -> ElectricityUsage | None:
    if electricity_usage_entry_exists(timestamp=timestamp):
        return None
    return ElectricityUsage.create( # type: ignore
        timestamp=datetime(year=timestamp[time_type.YEAR], month=timestamp[time_type.MONTH], day=1),
        entry=ElectricityUsage.select().count() + 1, # type: ignore
        pusage=pusage
    )

def add_oil_entry(timestamp: dict[time_type, int], pUSD: float) -> OilData | None:
    if oil_entry_exists(timestamp=timestamp):
        return None
    
    return OilData.create( # type: ignore
        timestamp=datetime(year=timestamp[time_type.YEAR], month=timestamp[time_type.MONTH], day=1),
        entry=OilData.select().count() + 1, # type: ignore
        pUSD=pUSD
    )

def get_weather_entry(timestamp: dict[time_type, int]) -> WeatherData | None:
    if not weather_entry_exists(timestamp=timestamp): return None
    return WeatherData.get( # type: ignore
        WeatherData.timestamp.year == timestamp[time_type.YEAR], # type:ignore
        WeatherData.timestamp.month == timestamp[time_type.MONTH] # type: ignore
    )

def get_oil_entry(timestamp: dict[time_type, int]) -> OilData | None:
    if not oil_entry_exists(timestamp=timestamp): return None
    return OilData.get( # type: ignore
        OilData.timestamp.year == timestamp[time_type.YEAR], # type: ignore
        OilData.timestamp.month == timestamp[time_type.MONTH] # type: ignore
    )

def get_electricity_usage(timestamp: dict[time_type, int]) -> ElectricityUsage | None:
    if not electricity_usage_entry_exists(timestamp=timestamp): return None
    return ElectricityUsage.get( # type: ignore
        ElectricityUsage.timestamp.year == timestamp[time_type.YEAR], # type: ignore
        ElectricityUsage.timestamp.month == timestamp[time_type.MONTH] # type: ignore
    )


if __name__ == "__main__":
    add_weather_entry(timestamp={time_type.YEAR: 2026, time_type.MONTH: 5}, tAvg=5.2, sSum=6.3, wAvg=4.6)

