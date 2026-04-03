import flet as ft
import cv2
import base64
import threading
import time
from datetime import datetime

def main(page: ft.Page):
    page.title = "Camera funcionando"

    cap = cv2.VideoCapture(1)

    # src obrigatório → string vazia funciona
    img = ft.Image(
        src="",
        width=400,
        height=300,
    )

    frame_atual = {"frame": None}
    rodando = {"ok": True}

    def loop_camera():
        while rodando["ok"]:
            ret, frame = cap.read()

            if not ret:
                continue

            frame_atual["frame"] = frame

            _, buffer = cv2.imencode(".jpg", frame)
            img.src_base64 = base64.b64encode(buffer).decode()

            try:
                page.update()
            except:
                break

            time.sleep(0.03)

    def capturar_foto(e):
        if frame_atual["frame"] is not None:
            nome = f"foto_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
            cv2.imwrite(nome, frame_atual["frame"])

            page.snack_bar = ft.SnackBar(ft.Text(f"Salvo: {nome}"))
            page.snack_bar.open = True
            page.update()

    def fechar(e):
        rodando["ok"] = False
        cap.release()

    page.on_close = fechar

    threading.Thread(target=loop_camera, daemon=True).start()

    page.add(
        ft.Text("Camera ao vivo"),
        img,
        ft.ElevatedButton("Capturar Foto", on_click=capturar_foto)
    )

ft.app(target=main)