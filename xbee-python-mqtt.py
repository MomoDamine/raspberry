import serial
import paho.mqtt.client as mqtt

BROKER = "test.mosquitto.org"
PORT = 1883

client = mqtt.Client()
client.connect(BROKER, PORT, 60)
client.loop_start()
print("Connexion au serveur MQTT")

# connexion XBee au coordinateur
xbee = serial.Serial('/dev/ttyACM0', 9600)
print("En attente des données ZigBee")

while True:
    valeur = xbee.readline().decode('utf-8', errors='ignore').strip()

    if ":" not in valeur:
        continue

    nom, mesure = valeur.split(":", 1)

    try:
        mesure = mesure.split()[0]

        if "Temperature" in nom:
            temperature = float(mesure)
            client.publish("maison/temperature", temperature)
            print("Température :", temperature, "°C")
        elif "Humidite" in nom:
            humidite = float(mesure)
            client.publish("maison/humidite", humidite)
            print("Humidité :", humidite, "%")
        elif "Luminosite" in nom:
            luminosite = int(mesure)
            client.publish("maison/luminosite", luminosite)
            print("Luminosité :", luminosite)
        elif "Detection lumiere" in nom:
            detection = int(mesure)
            client.publish("maison/detection", detection)
            print("Détection lumière :", detection)
    except (ValueError, IndexError):
        print("Ligne ignorée :", valeur)
