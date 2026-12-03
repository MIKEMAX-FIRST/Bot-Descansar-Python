import subprocess
import time

print("Vigilante de descanso activado.")

# Un bucle eterno: el programa revisará la hora sin detenerse
while True:
    # 1. Obtenemos la hora actual en formato de 24 horas (ejemplo: "22:00")
    hora_actual = time.strftime("%H:%M")
    
    # 2. Si el reloj marca las 10:00 PM (las 22:00 en formato militar)
    if hora_actual == "22:04":
        # Le ordenamos a Linux Mint lanzar una alerta flotante oficial
        for i in range(3):
            subprocess.run(["notify-send", "A DESCANSAR", "Apaga la PC y ve a dormir MIKEMAX."])
            subprocess.run(["paplay", "/usr/share/sounds/freedesktop/stereo/bell.oga"])
            time.sleep(20)

    # 3. Segundo recordatorio (22:10)
    elif hora_actual =="22:06":
        for i in range(3):
            subprocess.run(["notify-send", "ES EN SERIO", "Vete a dormir RIGHT NOW"])
            subprocess.run(["paplay", "/usr/share/sounds/freedesktop/stereo/bell.oga"])
            time.sleep(20)

    # 4. El apagado seguro cuando son las 22:11
    elif hora_actual == "22:07":
        print("Vigilante finalizado con éxito")
        break # aquí el BOT se retira de la RAM de forma limpia
        
    # 5. Revisión continua rápida para no perder el hilo del reloj
    time.sleep(1)

