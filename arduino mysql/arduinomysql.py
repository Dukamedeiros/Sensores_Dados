import serial
import mysql.connector
from datetime import datetime

# Configuração da porta serial (ajuste conforme seu PC)
ser = serial.Serial('COM6', 9600, timeout=1)

# Conexão com MySQL sem senha
db = mysql.connector.connect(
    host="localhost",
    user="root",   # padrão
    database="arduino_sensores"
)

cursor = db.cursor()

# Criação da tabela (execute uma vez)
cursor.execute("""
CREATE TABLE IF NOT EXISTS leituras (
    id INT AUTO_INCREMENT PRIMARY KEY,
    datahora DATETIME,
    temperatura FLOAT,
    umidade FLOAT,
    som INT
)
""")

print("Iniciando leitura...")

while True:
    linha = ser.readline().decode('latin1').strip()

    if linha:
        try:
            # Exemplo de linha recebida:
            # 23/7/2026 14:34:12 | Temp:25.0 | Umid:60.0 | Som:512
            partes = linha.split("|")
            datahora_str = partes[0].strip()
            temperatura = float(partes[1].split(":")[1])
            umidade = float(partes[2].split(":")[1])
            som = int(partes[3].split(":")[1])

            # Converte data/hora
            datahora = datetime.strptime(datahora_str, "%d/%m/%Y %H:%M:%S")

            # Insere no MySQL
            cursor.execute(
                "INSERT INTO leituras (datahora, temperatura, umidade, som) VALUES (%s, %s, %s, %s)",
                (datahora, temperatura, umidade, som)
            )
            db.commit()

            print("Inserido:", datahora, temperatura, umidade, som)

        except Exception as e:
            print("Erro ao processar linha:", linha, e)
