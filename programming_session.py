# car=49
# bike=34
# buses=56
# trucks=67

# cal=car+bike+buses+trucks
# c=(car/cal)*100
# b=(bike/cal)*100
# bus=(buses/cal)*100
# t=(trucks/cal)*100

# heavy_vehical=buses+trucks
# heavy_per=(heavy_vehical/cal)*100
# if heavy_per>40:
#     print("Traffic warning")
# else:
#     print("Traffic clear")
# print(f"""
# total vehicals: {cal:.2f}
# car percantage: {c:.2f}
# bus percantage: {bus:.2f}
# truck percantage: {t:.2f}
# bike percantage: {b:.2f}
# """)

# if car>bike and car>buses and car>trucks:
#     print("car count is high")
# elif bike>car and bike>buses and bike>trucks:
#     print("bike count is high")
# elif trucks>bike and trucks>buses and trucks>car:
#     print ("trucks count is high")
# elif buses>bike and buses>trucks and buses>car:
#     print("Buses count id high") 


# s_packets=96
# fail_packets=4
# total_packets=s_packets+fail_packets
# print(f"Total packets: {total_packets}")
# delivery=(s_packets/total_packets)*100
# print(f"packet delivery percentage: {delivery:.2f}")

# if s_packets<95:
#     print("communication failure")
# else:
#     print("communication successful")
# print(f"Number of missing packets: {fail_packets}")


# mininum=0
# maximum=25
# max_humidity=70
# accpet=eval(input("Enter current temprature: "))
# humidity=eval(input("Enter humidity: "))
# if  accpet>=mininum and accpet<=maximum and humidity<=max_humidity:
#     print("temperature and humidity are in limit")
#     print("Stroge enviromant is safe")
# else:
#     print("temperature and humidity are in accross limit")
#     print("Stroge enviromant is not safe")


# battery=100
# movement=5
# object=3
# heavy_lifting=12
# total_battery=battery-movement-object-heavy_lifting
# print(f"Total battery after different operations: {total_battery}%")

# if total_battery<10:
#     print("Robot need carging")
# else:
#     print("Robot can cantinue work")


total_data=500
it=100
hr=100
cc=100

total_con=it+hr+cc

it_per=(it/total_data)*100
hr_per=(hr/total_data)*100
cc_per=(hr/total_data)*100

print(f"""
Total internet= {total_data}Mbps
IT department allocate: {it}Mbps {it_per}% internet
HR department allocate: {hr}Mbps {hr_per}% internet
cc department allocate: {cc}Mbps {cc_per}% internet

remaining data: {total_data-total_con}Mbps
""")

if total_con<total_data:
    print("Internet is avaliable")
else:
    print("Over the internet")