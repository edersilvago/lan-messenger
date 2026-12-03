# Evidência TDD — tela única de envio em massa v1.59

## Problema

Existiam duas telas de envio em massa diferentes (uma pelo menu do grupo, outra
pelo menu do contato/principal), com comportamentos inconsistentes. Os usuários
offline não apareciam para serem marcados e a flag do grupo não marcava os
membros.

## Correção

Commit GREEN.

- Uma única tela de massa é usada de qualquer lugar (grupo, contato, menu
  principal).
- A flag do grupo marca ou desmarca todos os membros dele de uma vez.
- Com “Incluir usuários offline” marcado, os offline aparecem na lista e podem
  ser selecionados; a mensagem fica na fila local (SQLite) e é entregue quando
  o contato volta online.
- Protocolo P2P, SQLite, mensagens, notificações, transferências e regras de
  negócio permanecem inalterados.

## Validação focal

```text
OK massa pode incluir contatos offline
OK seletor Todos/Nenhum/Online/Offline da massa
OK flag do grupo marca e desmarca todos os membros
TESTE PRODUCTION FIXES: PASSOU
```

O teste focal passou no Python 3.13 e no Python 3.8.

## Validação completa

- Python 3.13.15: 31 suítes passaram.
- Python 3.8.10: 31 suítes passaram.
- Build moderno (Python 3.13 + PyInstaller 6.22.3) iniciado sem `_MEI`; versão `1.59`.
- Build legado (Python 3.8 + PyInstaller 5.13.2) iniciado sem `_MEI`; versão `1.59`.
- Inno Setup 6.7.3 compilou os dois instaladores.

SHA-256:

```text
8464585F8E770F376EED10337C778C95F7262358E59AA9EE2638471F0ABCEC4E  Setup_LANMessenger_win10_11_v1.59.exe
FD8067CADB0F04565BFE2DACDE28F078D0B0CF1063098CDA4A2265BD45CC6567  Setup_LANMessenger_win7_81_v1.59.exe
```
