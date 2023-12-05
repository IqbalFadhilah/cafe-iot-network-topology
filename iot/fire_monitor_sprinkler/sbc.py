from gpio import *
from time import *

# Variable untuk pengaturan fire sprinkler
fire_monitor = 0
alarm = 1

def main():
	
	# Menjalankan detektor api
	pinMode(fire_monitor, IN)
	pinMode(alarm, OUT)
	
	# Menjalankan detektor tekanan mobil
	while True:
		if digitalRead(fire_monitor) == LOW:
			digitalWrite(alarm, LOW)
		else:
			digitalWrite(alarm, HIGH)

if __name__ == "__main__":
	main()
