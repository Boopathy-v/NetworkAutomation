from netmiko import ConnectHandler
import pandas as pd
from concurrent.futures import ThreadPoolExecutor, as_completed


sheet = pd.read_excel("../devices_list.xlsx")


def find_version(IP):

    device={
        "host":str(IP),
        "device_type":"cisco_ios",
        "username":"admin",
        "password":"admin"
    }


    with ConnectHandler(**device) as conn:
        output = conn.send_command("sh ver")

    return IP, output




with ThreadPoolExecutor(max_workers = 5) as exe:
    futures ={exe.submit(find_version, IP): IP for IP in sheet["IP"]}

    for future in as_completed(futures):

        IP, output = future.result()
        sheet.loc[sheet["IP"] ==IP, "Output"] = output


sheet.to_excel("../devices_list.xlsx", index=False)
