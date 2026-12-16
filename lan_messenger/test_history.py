"""Teste do histórico com busca + lista de peers. Roda: python -m lan_messenger.test_history"""
from __future__ import annotations

import tempfile
from pathlib import Path

from .store import Store
from .history_view import sort_history_peers


def main() -> None:
    db = Path(tempfile.mkdtemp()) / "h.db"
    s = Store(db)
    s.add_message("1", "10.0.0.2", "in", "bom dia")
    s.add_message("2", "10.0.0.2", "out", "bom dia, Eder")
    s.add_message("3", "192.168.30.5", "in", "preciso do romaneio")
    assert s.list_peers() == ["10.0.0.2", "192.168.30.5"], s.list_peers()
    labels = {
        "10.0.0.2": "Julia Vitória",
        "192.168.30.5": "Almoxarifado",
    }
    assert sort_history_peers(list(labels), labels.get) == [
        "192.168.30.5", "10.0.0.2"
    ]
    print("OK usuários do histórico em ordem alfabética")
    w = s.messages_with("10.0.0.2")
    assert len(w) == 2 and w[0][1] == "bom dia", w
    r = s.search_messages("romaneio")
    assert len(r) == 1 and r[0][0] == "192.168.30.5", r
    r2 = s.search_messages("BOM DIA")  # LIKE é case-insensitive p/ ASCII
    assert len(r2) == 2, r2
    assert s.search_messages("zzz-nada") == []
    print("OK list_peers + messages_with + search_messages")

    # Conversa deve carregar as mensagens mais recentes, em ordem cronológica.
    for i in range(120):
        s.add_message(f"bulk-{i:03}", "10.0.0.9", "in", f"texto {i:03}")
    latest = s.messages_with_ids("10.0.0.9", limit=10)
    assert [row[0] for row in latest] == [
        f"bulk-{i:03}" for i in range(110, 120)
    ], latest
    assert [row[1] for row in s.messages_with("10.0.0.9", limit=3)] == [
        "texto 117", "texto 118", "texto 119"
    ]
    print("OK histórico recente não some após ultrapassar o limite")

    # Reentrega TCP do mesmo id não pode duplicar nem alterar a mensagem.
    assert s.add_message_once("dedup-1", "10.0.0.8", "in", "original") is True
    assert s.add_message_once("dedup-1", "10.0.0.8", "in", "duplicada") is False
    dedup = s.messages_with_ids("10.0.0.8")
    assert len(dedup) == 1 and dedup[0][2] == "original", dedup
    print("OK mensagem recebida é idempotente por id")

    # Janela de conversa mostra somente mensagens do dia atual.
    s.add_message("today-1", "10.0.0.7", "in", "mensagem de hoje")
    s.add_message("old-1", "10.0.0.7", "out", "mensagem antiga")
    s._conn.execute(
        "UPDATE messages SET ts=ts-172800 WHERE id='old-1'")
    s._conn.commit()
    today = s.messages_today_with_ids("10.0.0.7")
    assert [row[0] for row in today] == ["today-1"], today
    assert len(s.messages_with_ids("10.0.0.7")) == 2
    print("OK conversa limita exibição ao dia atual sem apagar histórico")

    print("TESTE HISTORY: PASSOU")


if __name__ == "__main__":
    main()
