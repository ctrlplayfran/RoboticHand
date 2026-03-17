import cv2  # Importa a biblioteca OpenCV para captura e manipulação de vídeo/imagens
import mediapipe as mp  # Importa o MediaPipe para detecção de mãos
import servo_braco3d as mao  # Importa o módulo criado para controlar os servos (arquivo servo_braco3d.py)

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)  # Inicializa a captura de vídeo pela webcam (DirectShow usado no Windows)

cap.set(3, 640)  # Define a largura da imagem da webcam para 640 pixels
cap.set(4, 480)  # Define a altura da imagem da webcam para 480 pixels

hands = mp.solutions.hands  # Acessa o módulo de mãos do MediaPipe
Hands = hands.Hands(max_num_hands=1)  # Cria um objeto para detectar no máximo 1 mão por vez
mpDwaw = mp.solutions.drawing_utils  # Utilitário do MediaPipe para desenhar os pontos e conexões da mão
\
while True:  # Loop infinito para processar os frames continuamente
    success, img = cap.read()  # Captura o frame da webcam
    frameRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)  # Converte o frame de BGR (OpenCV) para RGB (MediaPipe)
    results = Hands.process(frameRGB)  # Processa o frame com o modelo de detecção de mãos
    handPoints = results.multi_hand_landmarks  # Lista com os pontos (landmarks) detectados da(s) mão(s)
    h, w, _ = img.shape  # Pega altura e largura da imagem
    pontos = []  # Lista para armazenar os pontos convertidos para coordenadas de pixels
    #CONDIÇÕESr
    if handPoints:  # Se foram detectadas mãos
        for points in handPoints:  # Para cada mão detectada (nesse caso, só uma)
            mpDwaw.draw_landmarks(img, points, hands.HAND_CONNECTIONS)  # Desenha os pontos e conexões da mão na imagem

            for id, cord in enumerate(points.landmark):  # Para cada ponto da mão
                cx, cy = int(cord.x * w), int(cord.y * h)  # Converte coordenadas normalizadas para pixels
                # cv2.putText(img, str(id), (cx, cy + 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 2)  # (opcional) mostra o ID do ponto
                cv2.circle(img, (cx, cy), 4, (255, 0, 0), -1)  # Desenha um pequeno círculo azul em cada ponto
                pontos.append((cx, cy))  # Adiciona o ponto à lista

            if pontos:  # Se há pontos suficientes
                # Calcula a distância horizontal entre a base do dedo mínimo (ponto 17) e a ponta do polegar (ponto 4)
                distPolegar = abs(pontos[17][0] - pontos[4][0])

                # Calcula a diferença vertical entre base e ponta dos dedos
                distIndicador = pontos[5][1] - pontos[8][1]  # Indicador (aberto se ponta acima da base)
                distMedio = pontos[9][1] - pontos[12][1]  # Médio
                distAnelar = pontos[13][1] - pontos[16][1]  # Anelar
                distMinimo = pontos[17][1] - pontos[20][1]  # Mínimo

                # Controle do polegar
                if distPolegar < 80:  # Se o polegar estiver próximo da palma (fechado)
                    mao.abrir_fechar(10, 0)  # Fecha o polegar (servo no pino 10)
                else:
                    mao.abrir_fechar(10, 1)  # Abre o polegar

                # Controle do dedo indicador
                if distIndicador >= 1:  # Se a ponta estiver acima da base
                    mao.abrir_fechar(9, 1)  # Abre o indicador (pino 9)
                else:
                    mao.abrir_fechar(9, 0)  # Fecha
                    

                # Controle do dedo médio
                if distMedio >= 1:
                    mao.abrir_fechar(8, 1)  # Abre o médio (pino 8)
                else:
                    mao.abrir_fechar(8, 0)

                # Controle do dedo anelar
                if distAnelar >= 1:
                    mao.abrir_fechar(7, 1)  # Abre o anelar (pino 7)
                else:
                    mao.abrir_fechar(7, 0)

                # Controle do dedo mínimo
                if distMinimo >= 1:
                    mao.abrir_fechar(6, 1)  # Abre o mínimo (pino 6)
                else:
                    mao.abrir_fechar(6, 0)

    cv2.imshow('Imagem', img)  # Mostra a imagem com os pontos desenhados na tela
    cv2.waitKey(1)  # Aguarda 1 ms e atualiza a janela (mantém o loop rodando)