import pandas as pd
from datetime import datetime

def getSuperPrices(path: str = "./src/ems/data/Datenbanken/Benzinpreise_EU.csv"):
    dePrices = pd.read_csv(path, sep=";", usecols=["Date", "super 95"])
    dePrices["Date"] = pd.to_datetime(dePrices["Date"], format="%d.%m.%y")
    #print(dePrices)

    months: list[str] | dict[str, int] = []

    #print(dePrices.shape[0])
    for i in range(dePrices.shape[0]):
        item = dePrices.loc[i]
        months.append(datetime.strftime(item["Date"], "%Y-%m")) # type: ignore
    months = dict.fromkeys(months, [0, 0]) # type: ignore

    for i in range(dePrices.shape[0]):
        item = dePrices.loc[i]
        months[datetime.strftime(item["Date"], "%Y-%m")] = [ # type: ignore
            months[datetime.strftime(item["Date"], "%Y-%m")][0] + float(item["super 95"].replace(",", ".")), # type: ignore
            months[datetime.strftime(item["Date"], "%Y-%m")][1] + 1 # type: ignore
        ]

    df = pd.DataFrame([], columns=["Date", "price"])

    for date, prices in months.items(): # type: ignore
        df = pd.concat([df, pd.DataFrame(
            [[pd.to_datetime(date, format="%Y-%m"), prices[0] / prices[1]]], columns=["Date", "price"] # type: ignore
        )])
        #print(date, prices)
    return df

def getKilianDb(path: str = "./src/ems/data/Datenbanken/Kilian-Index.csv"):
    kilian = pd.read_csv(path, sep=";", usecols=["Date", "Value"])
    kilian = kilian.iloc[:706] # after that its just NaN values

    row = next(kilian.items())
    for i, item in enumerate(row[1]): # type: ignore
        month = item.split("-")[0]
        year = int(item.split("-")[1])
        if year > 50:
            item = month + "-" + str(year + 1900)
        else:
            item = month + "-" + str(year + 2000)

        kilian.at[i, "Date"] = item
        #print(f"{i}: {item}")

    kilian["Date"] = pd.to_datetime(kilian["Date"], format="%b-%Y")
    return kilian


print(getSuperPrices())
print(getKilianDb())

df = pd.merge(getKilianDb(), getSuperPrices(), on="Date", how="outer")
print(df)