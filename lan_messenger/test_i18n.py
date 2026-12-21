"""Teste de idiomas da interface. Roda: python -m lan_messenger.test_i18n"""
from __future__ import annotations

import tempfile

from . import profile
from .i18n import LANGUAGES, normalize_language, tr


def main() -> None:
    assert LANGUAGES == ("PortugueseBrazilian", "EnglishUS", "Spanish")
    assert normalize_language("EnglishUS") == "EnglishUS"
    assert normalize_language("Spanish") == "Spanish"
    assert normalize_language("fr") == "PortugueseBrazilian"
    assert tr("Configurações", "EnglishUS") == "Settings"
    assert tr("Configurações", "Spanish") == "Configuración"
    assert tr("Texto inexistente", "EnglishUS") == "Texto inexistente"

    tmp = tempfile.mkdtemp()
    p, settings = profile.load(base=tmp)
    settings.language = "Spanish"
    profile.save(p, settings, base=tmp)
    _, loaded = profile.load(base=tmp)
    assert loaded.language == "Spanish"
    profile.Settings(language="fr")  # normaliza idioma inválido
    assert profile.Settings(language="fr").language == "PortugueseBrazilian"
    print("OK idiomas PT-BR, English US e Español persistem e traduzem")


if __name__ == "__main__":
    main()
