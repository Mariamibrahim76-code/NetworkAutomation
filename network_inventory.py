#Python Network Automation
#Lesson 01: Network inventory

#Step1: Storing network device information

devices = [
    {
        "name" : "Router",
        "ip" : "192.168.1.1",
        "type" : "Cisco Router"
    },
    {
        "name" : "Switch",
        "ip" : "192.168/1.2",
        "type" : "Cisco Switch"
    },
    {
        "name": "Server",
        "ip" : "192.168.1.10",
        "type" : "Windows Server"
    },
    {
        "name" : "Printer",
        "ip" : "192.168.1.20",
        "type" : "Network Printer"
    }
]

#Displaying the information
print("------NETWORK DEVICE INVENTORY------")
print("=====================================")
for device in devices:
    print("Device:" , device["name"])
    print("Ip address:" , device["ip"])
    print("Type: ", device["type"])
    
    print("==================================")