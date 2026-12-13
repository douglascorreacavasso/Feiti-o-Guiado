# -*- coding: utf-8 -*-
"""Feitiço Guiado V2 como JANELA do Windows (pywebview, o mesmo do HIPNO·LAB), com efeito vidro. Claude, 06/12/2026.
Sobe o servidor local (127.0.0.1:8778) dentro do próprio processo e abre a janela; fechar a janela encerra tudo.
Se a porta já estiver em uso (a tela no navegador está aberta), só abre a janela em cima do servidor que já existe.
É o jeito PADRÃO de abrir (INICIAR.bat / INICIAR_V2.bat / INICIAR_JANELA.bat). O navegador do computador é a opção INICIAR_NAVEGADOR.bat.
Com --celular (INICIAR_CELULAR.bat): a janela abre no computador e, ao mesmo tempo, o celular entra pelo navegador, na rede de casa, com PIN novo a cada abertura.
Uso:  python -X utf8 feitico_v2\\janela_v2.py [--celular]"""
from __future__ import annotations
import os
import socket
import sys
import threading
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(AQUI))
import servidor_v2 as SV   # noqa: E402


def porta_ocupada(porta):
    with socket.socket() as s:
        s.settimeout(0.4)
        return s.connect_ex(("127.0.0.1", porta)) == 0


def main():
    porta = SV.PORTA
    if not porta_ocupada(porta):
        os.makedirs(SV.M.AUDIOS, exist_ok=True)
        threading.Thread(target=SV._trabalhador2, daemon=True).start()
        SV.FALA.ligar(SV.M.TTS)
        SV.aquecer_guias()
        srv = SV.S.ThreadingHTTPServer(("127.0.0.1", porta), SV.H2)
        if SV.quer_celular():       # janela no PC + navegador do celular com PIN (novo a cada abertura)
            SV.ligar_celular(srv)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        for _ in range(50):
            if porta_ocupada(porta):
                break
            time.sleep(0.1)
    url = f"http://127.0.0.1:{porta}/?janela=1"
    try:
        import webview
    except ImportError:
        print("pywebview não está neste Python; abrindo no navegador.")
        import webbrowser
        webbrowser.open(url)
        while True:
            time.sleep(3600)
    webview.create_window("Feitiço Guiado", url, width=1360, height=880, min_size=(980, 640), background_color="#1d1712", text_select=True)
    webview.start()


if __name__ == "__main__":
    main()
