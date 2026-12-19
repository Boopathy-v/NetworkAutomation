from netmiko import ConnectHandler
import pandas as pd

sheet = pd.read_excel("../devices_list.xlsx")
sheet.loc[sheet["IP"] == "10.10.10.5", "version"] =1

print (sheet.loc[sheet["IP"] == "10.10.10.5"])


# for index, row in sheet.iterrows():



#     device = {
#     'device_type':'cisco_ios',
#     'host': str(row["IP"]),
#     'username': 'admin',
#     'password':'admin'
#     }


#     with ConnectHandler(**device) as conn:
#         print(conn.send_command("sh ver"), index
        
#         )


