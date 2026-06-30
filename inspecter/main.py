import os
import platform
import socket
import uuid
import json
import time
import hashlib
from datetime import datetime
report={}

report["Operating System"]=platform.system()
report["Operating System Version"]=platform.release()

report["Processor"]=platform.processor()
report["Architecture"]=platform.machine()

report["Computer Name"]=platform.node()
#socket and uuid
report["Host Name"]=socket.gethostname()
report["IP Address"]=socket.gethostbyname(socket.gethostname())
report["Mac address"]=uuid.getnode()
#files
report["Current folder"]=os.getcwd()
report["Files"]=os.listdir()

#time
report["Genrated at"]=datetime.now().strftime("%d-%m-%Y %H:%M;%S")

print("=============SYSTEM INSPECTOR===============")
for key,value in report.items():
    print(f"{key}:{value}")
with open("report.json","w") as file:
    json.dump(report,file ,indent=4)
print("\nReport Saved Successfully")

