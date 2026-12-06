import pandas as pd

data = {
    "Hostname":["sw1","sw2","sw3","sw4"],
    "IP":["10.10.10.1","10.10.10.2","10.10.10.3","10.10.10.4"],
    "Location":["chennai", "Hyd","Blr", "Kochi"]
}

a = pd.DataFrame(data)

print (a.loc[1]["IP"])