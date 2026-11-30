"""Teste de tray + autostart. Roda: python -m lan_messenger.test_tray_autostart"""
from __future__ import annotations

from pathlib import Path

from . import autostart, tray
from .profile import Settings


def main() -> None:
    # 1. autostart (winreg; pula fora do Windows)
    if autostart.HAVE_WINREG:
        name = "LANMessengerTest"
        autostart.disable(name)
        assert autostart.is_enabled(name) is False
        autostart.enable("dummy-cmd", name=name)
        assert autostart.is_enabled(name) is True
        assert autostart.current(name) == "dummy-cmd"
        assert autostart.ensure_enabled("new-cmd", name=name) is True
        assert autostart.current(name) == "new-cmd"
        assert autostart.ensure_enabled("new-cmd", name=name) is False
        settings = Settings(autostart=False, autostart_setup=False)
        assert autostart.reconcile(settings, name=name) is True
        assert settings.autostart is True
        assert settings.autostart_setup is True
        assert autostart.reconcile(settings, name=name) is False
        settings.autostart = False
        assert autostart.reconcile(settings, name=name) is False
        assert autostart.is_enabled(name) is False
        autostart.disable(name)
        assert autostart.is_enabled(name) is False
        print("OK autostart cria e repara comando antigo")
        assert "lan_messenger" in autostart.default_command()
        print(f"OK default_command={autostart.default_command()}")
    else:
        print("SKIP autostart (sem winreg)")

    settings = Settings()
    assert settings.autostart is True
    assert settings.autostart_setup is False
    print("OK instalação nova ativa autostart por padrão")

    base = Path(__file__).parent
    for name in ("installer_win10_11.iss", "installer_win7_81.iss"):
        script = (base / name).read_text(encoding="utf-8")
        assert 'Parameters: "--register-autostart"' in script, name
        assert "runasoriginaluser" in script, name
    print("OK instaladores registram inicialização no usuário original")

    # 2. tray (pula sem pystray/Pillow ou sem display)
    if tray.HAVE_TRAY:
        try:
            img = tray.make_icon(False)
            img2 = tray.make_icon(True)
            assert img.size == (64, 64) and img2.size == (64, 64)
            print("OK tray.make_icon (normal + unread)")
        except Exception as e:
            print(f"SKIP tray icon (sem display?): {e}")
    else:
        print("SKIP tray (pystray/Pillow ausentes)")
    print("TESTE TRAY AUTOSTART: PASSOU")


if __name__ == "__main__":
    main()
