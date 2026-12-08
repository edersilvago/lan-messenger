"""Regressões observadas após implantação ampla.

Roda: python -m lan_messenger.test_production_fixes
"""
from __future__ import annotations

import ctypes
import tkinter as tk
from types import SimpleNamespace

from . import app_gui


def main() -> None:
    _root = tk.Tk()
    _root.withdraw()
    searchable = {
        "TI": [
            ("10.0.0.1", {"display": "Álvaro"}),
            ("10.0.0.2", {"display": "Bruna"}),
        ],
        "RH": [("10.0.0.3", {"display": "Ana"})],
    }
    assert app_gui.filter_roster_groups(searchable, "alv") == {
        "TI": [("10.0.0.1", {"display": "Álvaro"})],
    }
    assert app_gui.filter_roster_groups(searchable, "ANA") == {
        "RH": [("10.0.0.3", {"display": "Ana"})],
    }
    assert app_gui.filter_roster_groups(searchable, "z") == {}
    assert app_gui.filter_roster_groups(searchable, "") == searchable
    search_entry = SimpleNamespace(value="ana")
    search_entry.get = lambda: search_entry.value
    search_entry.delete = lambda *_args: setattr(search_entry, "value", "")
    search_app = SimpleNamespace(
        search_entry=search_entry, _roster_sig=("old",), refreshes=0)
    search_app._roster_search_query = lambda: (
        app_gui.App._roster_search_query(search_app))
    search_app.refresh = lambda: setattr(
        search_app, "refreshes", search_app.refreshes + 1)
    app_gui.App._clear_roster_search(search_app)
    assert search_entry.value == ""
    assert search_app._roster_sig == ()
    assert search_app.refreshes == 1
    print("OK pesquisa filtra contatos por nome durante a digitação")

    # massa envia para offline também (nova opção): hide_offline=False inclui offline
    with_offline = app_gui.roster.group_peers(
        {"10.0.0.1": {"display": "Ana", "status": "online"},
         "10.0.0.2": {"display": "Beto", "status": "offline"}},
        hide_offline=False)
    ips_off = [ip for ip, _info in with_offline.get("Geral", [])]
    assert "10.0.0.2" in ips_off, ips_off
    print("OK massa pode incluir contatos offline")

    # Quando não inclui offline, grupos sem membros online são removidos
    sem_offline = app_gui.roster.group_peers(
        {"10.0.0.1": {"display": "Ana", "status": "online"},
         "10.0.0.2": {"display": "Beto", "status": "offline"}},
        hide_offline=True)
    assert "Geral" in sem_offline, sem_offline
    ips_online = [ip for ip, _info in sem_offline.get("Geral", [])]
    assert ips_online == ["10.0.0.1"], ips_online
    print("OK grupos sem membros online são removidos quando offline não inclui")

    # seletor Todos / Nenhum / Online / Offline da nova tela de massa
    class _Menu:
        def set(self, _value):
            pass

    mass_app = SimpleNamespace(
        _mass_vars={
            "u:10.0.0.1": tk.BooleanVar(value=False),
            "u:10.0.0.2": tk.BooleanVar(value=False),
        },
        _mass_groups={"Geral": [
            ("10.0.0.1", {"status": "online"}),
            ("10.0.0.2", {"status": "offline"})]},
        _mass_select_menu=_Menu(),
    )
    mass_app._mass_select_all = app_gui.App._mass_select_all.__get__(
        mass_app, app_gui.App)
    mass_app._mass_groups_get_info = app_gui.App._mass_groups_get_info.__get__(
        mass_app, app_gui.App)
    mass_app._mass_select_all("Todos")
    assert mass_app._mass_vars["u:10.0.0.1"].get() is True
    assert mass_app._mass_vars["u:10.0.0.2"].get() is True
    mass_app._mass_select_all("Nenhum")
    assert mass_app._mass_vars["u:10.0.0.1"].get() is False
    assert mass_app._mass_vars["u:10.0.0.2"].get() is False
    mass_app._mass_select_all("Online")
    assert mass_app._mass_vars["u:10.0.0.1"].get() is True
    assert mass_app._mass_vars["u:10.0.0.2"].get() is False
    mass_app._mass_select_all("Offline")
    assert mass_app._mass_vars["u:10.0.0.1"].get() is False
    assert mass_app._mass_vars["u:10.0.0.2"].get() is True
    print("OK seletor Todos/Nenhum/Online/Offline da massa")

    # flag do grupo marca/desmarca todos os membros do grupo
    mass_app._mass_member_vars = {
        "Geral": [
            mass_app._mass_vars["u:10.0.0.1"],
            mass_app._mass_vars["u:10.0.0.2"],
        ],
    }
    mass_app._mass_toggle_group = app_gui.App._mass_toggle_group.__get__(
        mass_app, app_gui.App)
    mass_app._mass_vars["Geral"] = tk.BooleanVar(value=True)
    mass_app._mass_toggle_group("Geral")
    assert mass_app._mass_vars["u:10.0.0.1"].get() is True
    assert mass_app._mass_vars["u:10.0.0.2"].get() is True
    mass_app._mass_vars["Geral"].set(False)
    mass_app._mass_toggle_group("Geral")
    assert mass_app._mass_vars["u:10.0.0.1"].get() is False
    assert mass_app._mass_vars["u:10.0.0.2"].get() is False
    print("OK flag do grupo marca e desmarca todos os membros")

    # colar texto do Word/Excel/Notepad/navegador cola como texto, não como print
    class FakeEntry:
        def __init__(self, clipboard_text=""):
            self._clipboard = clipboard_text
            self.inserted = ""

        def clipboard_get(self):
            return self._clipboard

        def insert(self, _index, text):
            self.inserted = text

        def see(self, _index):
            pass

    paste_app = SimpleNamespace(entry=FakeEntry("texto copiado do Word"))
    result = app_gui.ChatWindow._on_paste.__get__(paste_app, app_gui.ChatWindow)()
    assert paste_app.entry.inserted == "texto copiado do Word", paste_app.entry.inserted
    assert result == "break", result
    print("OK colar texto da area de transferencia cola como texto")

    # sem texto no clipboard: nao quebra (imagem tratada por outro caminho)
    paste_app2 = SimpleNamespace(entry=FakeEntry(""))
    result2 = app_gui.ChatWindow._on_paste.__get__(paste_app2, app_gui.ChatWindow)()
    assert paste_app2.entry.inserted == ""
    assert result2 is None, result2
    print("OK colar sem texto nao insere nada")
    print("OK pesquisa filtra contatos por nome durante a digitação")

    groups_a = {
        "TI": [("10.0.0.1", {"status": "online"})],
        "RH": [("10.0.0.2", {"status": "offline"})],
    }
    groups_b = {
        "TI": [("10.0.0.1", {"status": "away"})],
        "RH": [("10.0.0.2", {"status": "online"})],
    }
    sig_a = app_gui.roster_layout_signature(groups_a, ["TI", "RH"], set())
    sig_b = app_gui.roster_layout_signature(groups_b, ["TI", "RH"], set())
    assert sig_a == sig_b, (sig_a, sig_b)
    groups_b["TI"].append(("10.0.0.3", {"status": "online"}))
    assert app_gui.roster_layout_signature(groups_b, ["TI", "RH"], set()) != sig_a
    print("OK presença atualiza linhas sem reconstruir toda a lista")

    class FakeBox:
        def __init__(self):
            self.children = []
            self.visible = []

        def winfo_children(self):
            return list(self.children)

    class FakeButton:
        def __init__(self, parent, **kwargs):
            self.parent = parent
            self.options = dict(kwargs)
            self.destroyed = False
            parent.children.append(self)

        def configure(self, **kwargs):
            self.options.update(kwargs)

        def bind(self, *_args, **_kwargs):
            pass

        def pack(self, before=None, **_kwargs):
            if self in self.parent.visible:
                self.parent.visible.remove(self)
            if before is None:
                self.parent.visible.append(self)
            else:
                self.parent.visible.insert(self.parent.visible.index(before), self)

        def pack_forget(self):
            if self in self.parent.visible:
                self.parent.visible.remove(self)

        def destroy(self):
            self.destroyed = True
            self.pack_forget()
            if self in self.parent.children:
                self.parent.children.remove(self)

    tree = SimpleNamespace(
        roster_box=FakeBox(),
        _roster_group_rows={},
        _roster_rows={},
        _item_group={},
        _item_ip={},
        _collapsed_groups=set(),
        _selected_ip="10.0.0.1",
        _load_icon=lambda *_args: None,
        _toggle_group=lambda _dept: None,
        _group_popup=lambda *_args: None,
        _on_user_click=lambda _ip: None,
        open_chat=lambda _ip: None,
        _user_popup=lambda *_args: None,
        disc=SimpleNamespace(is_stale=lambda _ip: False),
    )
    tree._roster_search_query = lambda: ""
    tree._roster_empty_row = FakeButton(
        tree.roster_box, text="Nenhum contato encontrado.")
    tree._update_roster_rows = lambda peers: app_gui.App._update_roster_rows(
        tree, peers)
    real_button = app_gui.ctk.CTkButton
    real_font = app_gui.ctk.CTkFont
    app_gui.ctk.CTkButton = FakeButton
    app_gui.ctk.CTkFont = lambda **kwargs: kwargs
    try:
        app_gui.App._reconcile_roster(tree, groups_a, ["TI", "RH"], {
            "10.0.0.1": {"display": "Ana", "status": "online"},
            "10.0.0.2": {"display": "Beto", "status": "offline"},
        })
        ana_row = tree._roster_rows["10.0.0.1"]
        ti_head = tree._roster_group_rows["TI"]
        app_gui.App._reconcile_roster(tree, {
            "TI": [("10.0.0.1", {"status": "online"}),
                   ("10.0.0.3", {"status": "online"})],
            "RH": [("10.0.0.2", {"status": "offline"})],
        }, ["TI", "RH"], {
            "10.0.0.1": {"display": "Ana", "status": "online"},
            "10.0.0.2": {"display": "Beto", "status": "offline"},
            "10.0.0.3": {"display": "Caio", "status": "online"},
        })
    finally:
        app_gui.ctk.CTkButton = real_button
        app_gui.ctk.CTkFont = real_font
    assert tree._roster_rows["10.0.0.1"] is ana_row
    assert tree._roster_group_rows["TI"] is ti_head
    assert not ana_row.destroyed and not ti_head.destroyed
    assert len(tree.roster_box.visible) == 5
    print("OK mudança estrutural reaproveita lista sem quadro vazio")

    x, y = app_gui.center_in_area(650, 620, (1920, 0, 3840, 1040))
    assert (x, y) == (2555, 210), (x, y)
    print("OK conversa centraliza no monitor da janela principal")

    rows = list(range(100))
    batch, next_index = app_gui.take_history_batch(rows, 0, 12)
    assert batch == list(range(12)) and next_index == 12
    print("OK histórico pode renderizar em lotes sem bloquear abertura")

    class Store:
        def __init__(self, inserted: bool):
            self.inserted = inserted

        def add_message_once(self, *_args):
            return self.inserted

    class Win:
        def winfo_exists(self):
            return True

    class Chat:
        def __init__(self, history_rows=()):
            self.win = Win()
            self.focused = False
            self.calls = []
            self._history_rows = list(history_rows)

        def incoming(self, *args, **kwargs):
            self.calls.append((args, kwargs))

    def make_app(inserted: bool, behavior: str = "foreground",
                 history_rows=()):
        app = SimpleNamespace()
        app.store = Store(inserted)
        app.settings = SimpleNamespace(
            incoming_behavior=behavior, log_enabled=False,
            snd_msg_mode="background", snd_repeat=False,
            sounds_enabled=False)
        app.chat_windows = {}
        app._group_window_for = lambda _ip: None
        app.peer_label = lambda _ip: "Ana"
        app.selected_info = lambda _ip: {"display": "Ana", "status": "online"}
        app.touches = 0
        app.touch = lambda: setattr(app, "touches", app.touches + 1)
        app._in_tray = False
        app.tray = None
        app.opened = []
        app.flashed = []

        def open_chat(ip, minimized=False):
            app.opened.append((ip, minimized))
            app.chat_windows[ip] = Chat(history_rows)

        app.open_chat = open_chat
        app._flash_chat_window = lambda chat: app.flashed.append(chat)
        return app

    duplicate = make_app(False)
    app_gui.App._on_msg(duplicate, {"id": "m1", "text": "oi"}, "10.0.0.2")
    assert duplicate.chat_windows == {}

    fresh = make_app(True, history_rows=[
        ("in", "nova", "08/12/2026 - 11:29:29", "m2", False, None)])
    app_gui.App._on_msg(fresh, {"id": "m2", "text": "nova"}, "10.0.0.2")
    calls = fresh.chat_windows["10.0.0.2"].calls
    assert len(calls) == 1 and calls[0][1]["append_history"] is False, calls
    assert fresh.touches == 0, "mensagem recebida não é atividade do usuário"
    print("OK reentrega e primeira abertura não duplicam mensagem")

    no_recent = make_app(True)
    app_gui.App._on_msg(no_recent, {"id": "m-recent-off", "text": "primeira"},
                        "10.0.0.2")
    no_recent_calls = no_recent.chat_windows["10.0.0.2"].calls
    assert no_recent_calls[0][1]["append_history"] is True, no_recent_calls
    print("OK primeira mensagem aparece sem histórico recente")

    minimized = make_app(True, behavior="minimize")
    app_gui.App._on_msg(minimized, {"id": "m3", "text": "abre"}, "10.0.0.3")
    assert "10.0.0.3" in minimized.chat_windows
    min_calls = minimized.chat_windows["10.0.0.3"].calls
    assert minimized.opened == [("10.0.0.3", True)], minimized.opened
    assert len(min_calls) == 1 and min_calls[0][1]["announce"] is False
    assert minimized.flashed == [minimized.chat_windows["10.0.0.3"]]
    print("OK modo foco cria conversa minimizada e somente pisca")

    existing = make_app(True, behavior="minimize")
    existing_chat = Chat()
    existing.chat_windows["10.0.0.4"] = existing_chat
    app_gui.App._on_msg(existing, {"id": "m4", "text": "pisca"}, "10.0.0.4")
    assert existing.opened == []
    assert existing_chat.calls[0][1]["announce"] is False
    assert existing.flashed == [existing_chat]
    print("OK modo foco não traz conversa existente ao primeiro plano")

    activated = []
    flashed = []
    real_flash = app_gui.flash_window
    announce = SimpleNamespace()
    announce.app = SimpleNamespace(
        _activate_chat_window=lambda chat: activated.append(chat))
    announce.win = object()
    announce.focused = False
    app_gui.flash_window = lambda win: flashed.append(win) or True
    try:
        app_gui.ChatWindow._announce(announce)
    finally:
        app_gui.flash_window = real_flash
    assert activated == [announce] and flashed == [announce.win]
    print("OK mensagem traz conversa à frente e pisca na barra")

    class WinCall:
        def __init__(self, result):
            self.result = result
            self.calls = []
            self.restype = None

        def __call__(self, *args):
            self.calls.append(args)
            return self.result

    get_ancestor = WinCall(9001)
    flash = WinCall(1)
    fake_windll = SimpleNamespace(user32=SimpleNamespace(
        GetAncestor=get_ancestor, FlashWindowEx=flash))
    real_windll = ctypes.windll
    ctypes.windll = fake_windll
    try:
        assert app_gui.flash_window(SimpleNamespace(winfo_id=lambda: 1234))
    finally:
        ctypes.windll = real_windll
    info = flash.calls[0][0]._obj
    assert get_ancestor.calls == [(1234, 2)], get_ancestor.calls
    assert info.hwnd == 9001 and info.dwFlags == 15 and info.uCount == 0, (
        info.hwnd, info.dwFlags, info.uCount)
    print("OK pisca botão raiz até usuário abrir a conversa")

    print("TESTE PRODUCTION FIXES: PASSOU")


if __name__ == "__main__":
    main()
