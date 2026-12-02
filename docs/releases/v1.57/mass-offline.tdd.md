# Evidência TDD — envio em massa para usuários offline v1.57

## Problema

A tela “Enviar Mensagem em Massa” listava somente contatos online
(`hide_offline=True`). Não havia como enviar uma mensagem para vários colegas
offline de uma vez; cada um precisava ser escolhido individualmente e a entrega
esperava o destino estar conectado.

## Falha reproduzida

Commit RED: (teste abaixo).

```text
AssertionError: '10.0.0.2' not in [...]   # contato offline excluído da massa
```

## Correção

Commit GREEN.

- Checkbox “Incluir usuários offline” adicionado ao diálogo de massa.
- Quando marcado, `hide_offline=False` lista contatos online e offline.
- Seleção por grupo e por contato individual preservada.
- Clique em Enviar grava cada mensagem na fila local (outbox via SQLite).
- Mensagens offline são entregues automaticamente quando o contato retorna,
  sem que o remetente precise manter a conversa aberta.
- Protocolo P2P, SQLite, mensagens, notificações e transferências permanecem
  inalterados.

## Validação focal

```text
OK massa pode incluir contatos offline
TESTE PRODUCTION FIXES: PASSOU
```

O teste focal passou no Python 3.13 e no Python 3.8.

## Validação completa

- Python 3.13.15: 31 suítes passaram.
- Python 3.8.10: 31 suítes passaram.
