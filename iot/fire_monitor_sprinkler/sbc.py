from gpio import *
from time import *

# pin
fireMonitors = [8, 9]
alarms = [0, 1]

totalFireMonitor = len(fireMonitors)

def onFire():
	global fireMonitors
	global totalFireMonitor

	noFire = True
	itr = 0

	while noFire==True and itr < totalFireMonitor:
		if digitalRead(fireMonitors[itr])==HIGH:
			noFire = False
		else:
			itr = itr + 1
	
	return noFire

def setAlarms(cond):
	global alarms
	for alarm in alarms:
		digitalWrite(alarm, cond)

def main():
	# Menjalankan detektor api
	for iot in fireMonitors:
		pinMode(iot, IN)
	for iot in alarms:
		pinMode(iot, OUT)
	
	# Menjalankan detektor tekanan mobil
	while True:
		if onFire()==True:
			setAlarms(LOW)
		else:
			setAlarms(HIGH)

if __name__ == "__main__":
	main()
