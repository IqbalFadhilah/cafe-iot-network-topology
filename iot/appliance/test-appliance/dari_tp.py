from gpio import *
from time import *
from ioeclient import *

lampPin = 1
acPin = 2
smartLEDPin = 3

lampStateDict = {"0" : 0, "1": 1, "2": 2}
digitalStateDict = {LOW : 0, HIGH: 1, "0": LOW, "1": HIGH}

def setup():
	global lampState, acState, smartLEDState
	lampState = "0"
	acState = LOW
	smartLEDState = 0
	
	customWrite(lampPin, lampState)
	digitalWrite(acPin, acState)
	analogWrite(smartLEDPin, smartLEDState)
	
	IoEClient.reportStates([lampStateDict[lampState], digitalStateDict[acState], smartLEDState])


def lampControl(value):
	global lampState
	lampState = value
	customWrite(lampPin, lampState)
	

def acControl(value):
	global acState
	acState = digitalStateDict[value]
	digitalWrite(acPin, acState)
	

def smartLEDControl(value):
	global smartLEDState
	smartLEDState = int(value)
	analogWrite(smartLEDPin, value)
	

def control(stateName, value):
	print(stateName + " : " + value)
	if stateName == "Lamp":
		lampControl(value)
	elif stateName == "AC":
		acControl(value)
	elif stateName == "Smart LED":
		smartLEDControl(value)
	IoEClient.reportStates([lampStateDict[lampState], digitalStateDict[acState], smartLEDState])


def main():
	IoEClient.setup({
		"type": "SBC0",
		"states": [
		{
			"name": "Lamp",
			"type": "options",
			"options": {
				"0": "Off",
				"1": "Dim",
				"2": "On",
			},
			"controllable": True
		},
		{
			"name": "AC",
			"type": "options",
			"options": {
				"0": "Off",
				"1": "On",
			},
			"controllable": True
		},
		{
			"name": "Smart LED",
			"type": "number",
			"minValue": 0,
			"maxValue": 1023,
			"controllable": True
		}
		]
	});
	
	pinMode(lampPin, OUT)
	pinMode(acPin, OUT)
	
	setup()
	
	IoEClient.onStateSet(control)
	
	while True:
		delay(1000)

if __name__ == "__main__":
	main()
