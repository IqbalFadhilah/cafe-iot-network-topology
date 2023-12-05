from gpio import *
from time import *

pintu = 1;
pembaca = A0;

def main():
	pinMode(pintu, OUTPUT);
	pinMode(pembaca, INPUT);

	while True:
		if analogRead(pembaca) == 0:
			customWrite(pintu,1)
		else: 
			customWrite(pintu,0)
		
		digitalWrite(1, HIGH);
		delay(1000);
		digitalWrite(1, LOW);
		delay(500);

if __name__ == "__main__":
	main()