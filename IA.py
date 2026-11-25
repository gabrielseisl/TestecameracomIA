
import cv2
from ultralytics import YOLO

print("Carregando inteligencia artificial...")


modelo = YOLO("yolo11n.pt")


url = "http://192.168.101.17:8080/video"
camera = cv2.VideoCapture(url)

if not camera.isOpened():
    print("Erro ao conectar com a camera!")
    exit()

print("IA INICIADA!")
print("Pressione Q para sair.")

while True:

    sucesso, imagem = camera.read()

    if not sucesso:
        print("Erro ao receber imagem!")
        break

    resultados = modelo.predict(
        imagem,
        conf=0.45,
        verbose=False
    )

    video = resultados[0].plot()

  
    cv2.namedWindow("MINHA INTELIGENCIA ARTIFICIAL", cv2.WINDOW_NORMAL)

    cv2.resizeWindow("MINHA INTELIGENCIA ARTIFICIAL", 800, 450)

    cv2.imshow("MINHA INTELIGENCIA ARTIFICIAL", video)

    tecla = cv2.waitKey(1) & 0xFF

    if tecla == ord("q") or tecla == 27:
        break

    if cv2.getWindowProperty(
        "MINHA INTELIGENCIA ARTIFICIAL",
        cv2.WND_PROP_VISIBLE
    ) < 1:
        break

camera.release()
cv2.destroyAllWindows()

print("IA encerrada!")
