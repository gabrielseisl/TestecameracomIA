
import cv2

#ip da camera necessesario para conexão.
url = 

camera = cv2.VideoCapture(url)

if not camera.isOpened():
    print("Erro ao conectar!")
    exit()

print("Camera conectada!")
print("Aperte Q ou feche a janela para sair.")

while True:
    sucesso, imagem = camera.read()

    if not sucesso:
        print("Erro ao receber imagem")
        break

    cv2.imshow("Minha camera Android", imagem)

    tecla = cv2.waitKey(1) & 0xFF


    if tecla == ord("q") or tecla == 27:
        break

    if cv2.getWindowProperty(
        "Minha camera Android",
        cv2.WND_PROP_VISIBLE
    ) < 1:
        break

camera.release()
cv2.destroyAllWindows()
cv2.waitKey(1)

print("Camera encerrada!")
