from pyfirmata import Arduino, SERVO  # Importa a biblioteca PyFirmata e a constante SERVO
import time  # Importa a biblioteca time para usar delays

board = Arduino('COM3')  # Conecta ao Arduino na porta COM4

# Define os pinos digitais conectados aos servos
pin1 = 10
pin2 = 9
pin3 = 8
pin4 = 7
pin5 = 6

# Configura os pinos como controle de servo
board.digital[pin1].mode = SERVO
board.digital[pin2].mode = SERVO
board.digital[pin3].mode = SERVO
board.digital[pin4].mode = SERVO
board.digital[pin5].mode = SERVO

# Função para rotacionar um servo para um determinado ângulo
def rotateServo(pino, angle):
    board.digital[pino].write(angle)  # Envia o ângulo para o pino do servo
    time.sleep(0.015)  # Aguarda um pequeno tempo para o movimento ocorrer

# Função para abrir (on_off == 1) ou fechar (on_off == 0) o servo em determinado pino
def abrir_fechar(pin, on_off):
    if on_off == 1:  # Se for para abrir
        rotateServo(pin, 0)  # Move o servo para 0 graus (posição aberta)
    elif on_off == 0 and pin != 10 and pin != 9:  # Se for para fechar e não for os pinos 10 ou 9
        rotateServo(pin, 140)  # Fecha até 140 graus
    elif on_off == 0 and pin == 10:  # Se for o pino 10
        rotateServo(pin, 150)  # Fecha até 150 graus
    elif on_off == 0 and pin == 9:  # Se for o pino 9
        rotateServo(pin, 180)  # Fecha até 180 graus

# Função de teste para mover todos os servos em sequência
def testeTodos():
    rotateServo(pin1, 0)  # Move o servo do pino 10 para 0 graus
    rotateServo(pin2, 0)  # Move o servo do pino 9 para 0 graus
    rotateServo(pin3, 0)  # Move o servo do pino 8 para 0 graus
    rotateServo(pin4, 0)  # Move o servo do pino 7 para 0 graus
    rotateServo(pin5, 0)  # Move o servo do pino 6 para 0 graus
    time.sleep(1)  # Espera 1 segundo

    rotateServo(pin1, 150)  # Move o servo do pino 10 para 150 graus
    time.sleep(1)  # Espera 1 segundo
    rotateServo(pin1, 0)  # Retorna para 0 graus
    time.sleep(1)  # Espera 1 segundo

    rotateServo(pin2, 130)  # Move o servo do pino 9 para 130 graus
    time.sleep(1)  # Espera 1 segundo
    rotateServo(pin2, 0)  # Retorna para 0 graus
    time.sleep(1)  # Espera 1 segundo

    rotateServo(pin3, 130)  # Move o servo do pino 8 para 130 graus
    time.sleep(1)  # Espera 1 segundo
    rotateServo(pin3, 0)  # Retorna para 0 graus
    time.sleep(1)  # Espera 1 segundo

    rotateServo(pin4, 130)  # Move o servo do pino 7 para 130 graus
    time.sleep(1)  # Espera 1 segundo
    rotateServo(pin4, 0)  # Retorna para 0 graus
    time.sleep(1)  # Espera 1 segundo

    rotateServo(pin5, 130)  # Move o servo do pino 6 para 130 graus
    time.sleep(1)  # Espera 1 segundo
    rotateServo(pin5, 0)  # Retorna para 0 graus
    time.sleep(2)  # Espera 2 segundos no final do teste
