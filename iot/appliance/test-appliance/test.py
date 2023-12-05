from gpio import *
from time import *
from ioeclient import *

# Pin Mesin kopi
appliancePins = [0, 1]
totalAppliancePins = len(appliancePins)
startTime = [0, 0]
activeDuration = [0, 0]

pushButton = 9 # untuk sementara gunakan pushButton, nantinya akan diintegrasikan dengan web

def main():
	# lakukan pin mode terlebih dahulu
	startAppliance()
	pinMode(pushButton, IN)

	# gunakan variable global di atas
	global appliancePins
	global totalAppliancePins
	idlePinIdx = 0

	while True:
		# deteksi adanya trigger untuk menyalakan mesin kopi
		if digitalRead(pushButton, HIGH):
			# periksa apakah mesin kopi yang ditunjukkan dalam kondisi tidak dipakai
			if customRead(appliancePins[idlePinIdx]) == "0":
				# nyalakan mesin kopi dan catat waktu mulai
				customWrite(appliancePins[idlePinIdx], "1")
				startTime[idlePinIdx] = time()

				delay(500) # mencegah terlalu error blink, berikan delay

				# pilih mesin kopi lain untuk dinyalakan selanjutnya
				idlePinIdx = idlePinIdx + 1
				idlePinIdx = idlePinIdx % 2
				print("mesin selanjutnya", idlePinIdx)

		# periksa seluruh kondisi mesin kopi
		itr = 0
		while itr < totalAppliancePins:
			# apabila ada yang menyala, hitung durasi
			if customRead(appliancePins[itr]) == "1":
				activeDuration[itr] = int(time()) - startTime[itr]

			# apabila mesin menyala, matikan jika sudah berjalan 5 detik
			if activeDuration[itr] > 5:
				print("mesin dimatikan")
				customWrite(appliancePins[itr], "0")

				# nolkan kembali sebagai kondisi dipastikan mesin tidak aktif
				activeDuration[itr] = 0

				delay(500) # mencegah terlalu error blink, berikan delay
				
			itr = itr + 1
			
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
		}
		]
	});

def startAppliance():
	global appliancePins
	for pin in appliancePins:
		pinMode(pin, OUT)
		pinMode(pin, IN)
		customWrite(pin, "0")

if __name__ == "__main__":
	main()
