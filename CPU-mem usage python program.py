#CPU/mem usage monitor program
#print output
#display message "too many resources being used" if above 5% usage
#psutil module


import psutil
import time

def cpu_track():
    cpu = psutil.cpu_percent(interval=2)
    return(cpu)
def mem_track():
    mem = psutil.virtual_memory()  
    return(mem.percent)

print("This program will monitor your CPU and memory usage. To continue, press Y." "\n" 
      "To exit the program, press N." "To exit the monitoring, press Ctrl + C.")

while True:
    user_input = input("").upper()
    
    if user_input == "Y":
        print("Program beginning...")
        time.sleep(3)
        while True:
            cpu_call = cpu_track()
            mem_call = mem_track()  
            print(f"CPU usage = {cpu_call}%" "\n" 
                    f"Mem Usage = {mem_call}%")
            time.sleep(3)
            if cpu_call >= 15:
                print("Too many resources being utilized! ")
    
    elif user_input == "N":
        print("Goodbye")
        break
    
    
    else:
        print("Please enter the correct choices! ")



    
