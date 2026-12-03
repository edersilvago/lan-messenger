# Evidência TDD — copiar texto das mensagens v1.64

## Comportamento

- Botão direito em mensagem recebida mostra **Copiar**.
- Botão direito em mensagem enviada mostra **Copiar**.
- A opção coloca texto integral da mensagem no clipboard do Windows.
- **Responder** continua disponível no mesmo menu.

## Validação focal

```text
OK copia texto recebido e enviado
TESTE REPLY: PASSOU
```

O teste focal passou no Python 3.13 e no Python 3.8.

## Validação adicional

- 30 de 31 suítes passaram em Python 3.13.
- `test_single_instance.py` ficou bloqueado porque
  `C:\Program Files\LANMessenger\LANMessenger.exe` já ocupava
  `127.0.0.1:50009`.
- Executável moderno iniciado; versão `1.64`.
- Executável legado iniciado; versão `1.64`.
- Inno Setup 6.7.3 compilou os dois instaladores.

SHA-256:

```text
5AB42DCD03BA4F48E0B07899AC572B1A236A05E46C4F7A52AEF8439E8375BCD7  Setup_LANMessenger_win10_11_v1.64.exe
A81DA48EE4E1B3178697CA6876D19E7DD0B6B407A1BEF832CA8E3F315289F2E7  Setup_LANMessenger_win7_81_v1.64.exe
```
