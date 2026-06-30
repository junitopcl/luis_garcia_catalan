import psutil
from datetime import datetime

cpu = psutil.cpu_percent(interval=1)
memoria = psutil.virtual_memory().percent
disco = psutil.disk_usage("/").percent
fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

print(f"Fecha y hora: {fecha}")
print(f"Uso de CPU: {cpu}%")
print(f"Uso de memoria RAM: {memoria}%")
print(f"Uso de disco: {disco}%")

if cpu > 85 or memoria > 85 or disco > 85:
    print("Alerta: uno o más recursos del sistema presentan uso elevado.")
else:
    print("Estado del servidor: normal.")
