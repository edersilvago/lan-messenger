# Evidência TDD — ausência automática reversível v1.52

## Falha reproduzida

Commit RED: `3aa3b0d`.

O teste mostrou que não existia uma regra completa para retornar de Ausente:

```text
AttributeError: module 'lan_messenger.app_gui' has no attribute 'automatic_presence_status'
```

Também confirmou que uma mensagem recebida chamava `touch()`, contando tráfego
de rede como se fosse atividade do usuário.

## Correção

Commit GREEN: `9f5d885`.

- `system_idle_seconds()` usa `GetLastInputInfo` do Windows.
- `automatic_presence_status()` trata ida e retorno da ausência automática.
- Teclado ou mouse em qualquer aplicativo restaura Disponível.
- Atividade dentro do LAN Messenger restaura imediatamente.
- Mensagens recebidas não alteram mais o estado de inatividade.
- Status definidos manualmente permanecem protegidos.

## Validação focal

```text
OK ausência automática acompanha inatividade real
OK status_msg no beacon (com + sem compat)
TESTE STATUS112: PASSOU
TESTE PRODUCTION FIXES: PASSOU
```

Os testes focais passaram no Python 3.13 e no Python 3.8.

## Validação completa

- Python 3.13.15: 31 suítes passaram.
- Python 3.8.10: 31 suítes passaram.
- PyInstaller 6.22.3 gerou o executável Windows 10/11 com versão `1.52`.
- PyInstaller 5.13.2 gerou o executável Windows 7/8.1 com versão `1.52`.
- Inno Setup 6.7.3 compilou os dois instaladores.

SHA-256:

```text
A42737D1C5D04AD1214AD0762E892CA1B6B73B7D3CE566067E9DD6F5D677B065  Setup_LANMessenger_win10_11_v1.52.exe
B04F1632CF875FC0238D4F3609F0528AA8D377623A2E0FEE5BD217C314CAB92F  Setup_LANMessenger_win7_81_v1.52.exe
```
