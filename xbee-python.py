import serial

xbee = serial.Serial('/dev/ttyACM0', 9600)
print ("en attente des donnees")
while True:
    valeur = xbee.readline().decode().strip()

    if valeur.startswith("Temperature:") and "," in valeur:
        donnees = valeur.split(",")

        temperature = float(donnees[0].split(":")[1])
        humidite = float(donnees[1].split(":")[1])
        luminosite = int(donnees[2].split(":")[1])

        print("Temperature :", temperature, "°C")
        print("Humidite :", humidite, "%")
        print("luminosite :", luminosite)
