"""Teste da v1.30: responder mensagem específica (citação no balão).

Roda: python -m lan_messenger.test_reply
"""
from __future__ import annotations

import tempfile
from pathlib import Path

import customtkinter as ctk

from lan_messenger import app_gui, chat, protocol
from lan_messenger.store import Store


def main() -> None:
    # 1. protocolo: reply só quando pedido, com limites
    m = protocol.make_msg("A", "a", "oi")
    assert "reply" not in m, m
    m2 = protocol.make_msg("A", "a", "oi",
                           reply={"id": "m9", "name": "Ana", "text": "olá"})
    assert m2["reply"] == {"id": "m9", "name": "Ana", "text": "olá"}, m2
    m3 = protocol.make_msg("A", "a", "oi", reply={"id": "x", "name": "N" * 200,
                                                  "text": "T" * 900})
    assert len(m3["reply"]["name"]) == 80
    assert len(m3["reply"]["text"]) == 300
    assert m3["id"] and m3["type"] == "msg"
    typing = protocol.make_typing(True)
    assert typing == {"type": "typing", "active": True}, typing
    print("OK protocolo (reply opcional + limites)")

    # 2. banco: citação ligada à mensagem e por peer
    db = Path(tempfile.mkdtemp(prefix="lm_reply_")) / "h.db"
    s = Store(db)
    s.add_message("m1", "10.0.0.2", "in", "mensagem original")
    s.add_message("m2", "10.0.0.2", "out", "minha resposta")
    s.set_reply("m2", "m1", "Ana", "mensagem original")
    got = s.get_reply("m2")
    assert got == {"id": "m1", "name": "Ana", "text": "mensagem original"}, got
    assert s.get_reply("m1") is None
    reps = s.replies_with("10.0.0.2")
    assert reps == {"m2": got}, reps
    assert s.replies_with("10.0.0.9") == {}
    print("OK banco (set/get/replies_with)")

    # 3. balão: citação renderiza com autor + trecho
    ctk.set_appearance_mode("Light")
    r = ctk.CTk()
    r.withdraw()
    try:
        host = ctk.CTkScrollableFrame(r, width=500, height=400)
        host.pack()
        row = app_gui.build_bubble(
            host, "out", "ok",
            app_gui.bubble_clock("out", "14/10/2026 - 08:12:33"),
            reply={"id": "m1", "name": "Ana", "text": "mensagem original"})
        texts = []

        def walk(w):
            for c in w.winfo_children():
                if isinstance(c, ctk.CTkLabel):
                    texts.append(str(c.cget("text")))
                elif isinstance(c, app_gui.tk.Text):
                    texts.append(c.get("1.0", "end-1c"))
                walk(c)

        walk(row)
        assert "Ana" in texts, texts
        assert "mensagem original" in texts, texts
        assert "ok" in texts
        r.update_idletasks()  # teste direto, fora de callback Tk
        bubble = next(c for c in row.winfo_children()
                      if isinstance(c, ctk.CTkFrame))
        quote = next(c for c in bubble.winfo_children()
                     if isinstance(c, ctk.CTkFrame))
        assert quote.winfo_height() < 100, quote.winfo_height()
        # sem reply: sem citação
        row2 = app_gui.build_bubble(host, "in", "só texto")
        texts2 = []

        def walk2(w):
            for c in w.winfo_children():
                if isinstance(c, ctk.CTkLabel):
                    texts2.append(str(c.cget("text")))
                elif isinstance(c, app_gui.tk.Text):
                    texts2.append(c.get("1.0", "end-1c"))
                walk2(c)

        walk2(row2)
        non_empty = [t for t in texts2 if t]
        assert "só texto" in non_empty and len(non_empty) == 1, texts2
        print("OK balão (citação compacta; sem reply = label único)")
    finally:
        try:
            r.destroy()
        except Exception:
            pass

    # 4. barra de prévia: mostra e cancela
    class Lbl:
        def __init__(self):
            self.text = ""

        def configure(self, **kw):
            self.text = str(kw.get("text", ""))

    class Bar:
        packed = False

        def pack(self, **kw):
            self.packed = True

        def pack_forget(self):
            self.packed = False

    stub = type("S", (), {})()
    stub._reply = None
    stub._reply_lbl = Lbl()
    stub._reply_excerpt = Lbl()
    stub._reply_bar = Bar()
    stub.entry = type("E", (), {"focus_set": lambda self: None})()
    app_gui.ChatWindow._start_reply(stub, "m1", "Ana", "mensagem original")
    assert stub._reply == {"id": "m1", "name": "Ana", "text": "mensagem original"}
    assert stub._reply_lbl.text == "Respondendo a Ana"
    assert stub._reply_excerpt.text == "mensagem original"
    assert stub._reply_bar.packed is True
    app_gui.ChatWindow._clear_reply(stub)
    assert stub._reply is None and stub._reply_bar.packed is False
    print("OK prévia da resposta (mostrar/cancelar)")

    # 5. ENTER enfileira com citação; não chama socket na thread da UI
    queued: dict = {}
    real_send = chat.send_message

    class Entry:
        def get(self, *a):
            return "minha resposta"

        def delete(self, *a):
            pass

    class Disc:
        def is_stale(self, ip):
            return False

    class Profile:
        def effective_display(self):
            return "Eder"

    class App:
        pass

    app = App()
    app.store = s
    app.settings = object()
    app.disc = Disc()
    app.profile = Profile()
    app.key = None
    app.selected_info = lambda ip: {"status": "online"}
    app.touch = lambda: None
    app.peer_label = lambda ip: "Ana"
    app.queue_outgoing = lambda ip, text, **kw: queued.update(
        {"ip": ip, "text": text, **kw})

    cw = app_gui.ChatWindow.__new__(app_gui.ChatWindow)
    cw.app = app
    cw.ip = "10.0.0.2"
    cw.entry = Entry()
    cw._reply = {"id": "m1", "name": "Ana", "text": "mensagem original"}
    def forbidden_send(*_a, **_k):
        raise AssertionError("socket não pode rodar na thread do ENTER")

    chat.send_message = forbidden_send
    try:
        app_gui.ChatWindow.send(cw)
    finally:
        chat.send_message = real_send
    assert queued["ip"] == "10.0.0.2"
    assert queued["text"] == "minha resposta"
    assert queued["reply"] == {"id": "m1", "name": "Ana",
                               "text": "mensagem original"}, queued
    assert queued["offline"] is False
    print("OK ENTER instantaneo (citação vai para fila; sem socket na UI)")

    # 6. funções novas presentes
    for name in ("_bubble_menu", "_copy_message", "_start_reply", "_clear_reply",
                 "_bind_bubble_menu", "_bubble_dblclick",
                 "_focus_from_click"):
        assert callable(getattr(app_gui.ChatWindow, name)), name
    print("OK metodos da resposta")

    # 6b. botão direito copia texto de mensagens recebidas e enviadas
    class ClipboardWin:
        def __init__(self):
            self.value = ""

        def clipboard_clear(self):
            self.value = ""

        def clipboard_append(self, text):
            self.value += text

        def update_idletasks(self):
            pass

    copy_stub = type("CopyStub", (), {})()
    copy_stub.win = ClipboardWin()
    app_gui.ChatWindow._copy_message(copy_stub, "mensagem recebida")
    assert copy_stub.win.value == "mensagem recebida", copy_stub.win.value
    app_gui.ChatWindow._copy_message(copy_stub, "mensagem enviada")
    assert copy_stub.win.value == "mensagem enviada", copy_stub.win.value
    print("OK copia texto recebido e enviado")

    # clique no fundo da conversa agenda foco no campo de texto
    focused = []

    class FocusWin:
        def after(self, delay, callback):
            assert delay == 0
            callback()

    focus_stub = type("FocusStub", (), {})()
    focus_stub.win = FocusWin()
    focus_stub._focus_entry = lambda: focused.append(True)
    event = type("Event", (), {"widget": focus_stub.win})()
    app_gui.ChatWindow._focus_from_click(focus_stub, event)
    assert focused == [True], focused
    print("OK clique na conversa leva foco ao texto")

    # 7. duplo-clique dispara a resposta (v1.31)
    stub2 = type("S2", (), {})()
    stub2._reply = None
    got = {}

    def fake_start(mid, who, text):
        got.update({"id": mid, "name": who, "text": text})

    stub2._start_reply = fake_start
    stub2.app = type("A", (), {"peer_label": lambda s, ip: "Ana"})()
    stub2.ip = "10.0.0.2"
    row = type("R", (), {"_mid": "m9"})()
    app_gui.ChatWindow._bubble_dblclick(stub2, None, row, "in",
                                        "e aí?", "")
    assert got == {"id": "m9", "name": "Ana", "text": "e aí?"}, got
    # sem id (balão de sistema): não faz nada
    got.clear()
    app_gui.ChatWindow._bubble_dblclick(stub2, None, type("R2", (), {})(),
                                        "in", "x", "")
    assert got == {}, got
    print("OK duplo-clique responde")

    # 8. centralizar não roda eventos Tk dentro do callback (crash v1.30/1.32)
    class FakeWin:
        def update_idletasks(self):
            raise AssertionError("center_window não pode chamar update_idletasks")

        def winfo_width(self):
            return 100

        def winfo_height(self):
            return 100

        def winfo_screenwidth(self):
            return 1920

        def winfo_screenheight(self):
            return 1080

        def geometry(self, g):
            self.g = g

    fw = FakeWin()
    app_gui.center_window(fw, None)
    assert fw.g.startswith("+"), fw.g
    print("OK center_window sem update recursivo")

    # center_soon agenda uma vez; não usa <Map> nem after_idle
    class SoonWin(FakeWin):
        def __init__(self):
            self.jobs = []

        def after(self, ms, callback):
            self.jobs.append((ms, callback))
            return "job-1"

        def after_cancel(self, job):
            self.cancelled = job

        def bind(self, *args, **kwargs):
            raise AssertionError("center_soon não pode ligar <Map>")

    sw = SoonWin()
    app_gui.center_soon(sw)
    assert len(sw.jobs) == 1 and sw.jobs[0][0] == 80, sw.jobs
    sw.jobs[0][1]()
    assert sw.g.startswith("+"), sw.g
    print("OK center_soon agenda uma vez")

    # 9. fechamento conta mensagens e arquivos ainda não confirmados
    close_stub = type("CloseStub", (), {})()
    close_stub._pending = {"m1": object()}
    close_stub._sending = True
    close_stub.ip = "10.0.0.2"
    close_stub.app = type(
        "CloseApp", (), {
            "store": type("CloseStore", (), {
                "pending_ids": lambda self, _ip: {"m1", "m2"}
            })()
        })()
    assert app_gui.ChatWindow._pending_delivery_counts(close_stub) == (2, 1)
    empty_stub = type("EmptyStub", (), {})()
    empty_stub._pending = {}
    empty_stub._sending = False
    empty_stub.ip = "10.0.0.2"
    empty_stub.app = close_stub.app
    assert app_gui.ChatWindow._pending_delivery_counts(empty_stub) == (2, 0)
    print("OK contagem de pendências ao fechar")

    old_askyesno = app_gui.messagebox.askyesno
    try:
        app_gui.messagebox.askyesno = lambda *args, **kwargs: False
        close_stub.win = object()
        close_stub._pending_delivery_counts = (
            lambda: app_gui.ChatWindow._pending_delivery_counts(close_stub))
        app_gui.ChatWindow._on_close(close_stub)
        assert close_stub._sending is True
    finally:
        app_gui.messagebox.askyesno = old_askyesno
    print("OK cancelamento preserva envio ao fechar")

    print("TESTE REPLY: PASSOU")


if __name__ == "__main__":
    main()
