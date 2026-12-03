# Evidência TDD — selecionar parte das mensagens v1.65

## Comportamento

- O texto recebido pode ser selecionado com o mouse.
- O texto enviado pode ser selecionado com o mouse.
- `Ctrl+C` copia somente trecho selecionado.
- Links continuam clicáveis.
- Botão direito continua copiando mensagem inteira.

## Validação

```text
TESTE BUBBLES: PASSOU
TESTE LINKS: PASSOU
TESTE REPLY: PASSOU
```

- 30/30 suítes passaram no Python 3.13.
- 30/30 suítes passaram no Python 3.8.
- `test_single_instance.py` não foi incluído porque
  `C:\Program Files\LANMessenger\LANMessenger.exe` ocupava
  `127.0.0.1:50009`.
- Executável moderno iniciado; versão `1.65`.
- Executável legado iniciado; versão `1.65`.
- Inno Setup 6.7.3 compilou os dois instaladores.

SHA-256:

```text
67E5FEE0A0CECE78F36BD7C015DB9D303FACF943E8A60ADC7C9560E7BDC1AD77  Setup_LANMessenger_win10_11_v1.65.exe
702793FC63C9596CB2AA993B96E31708A788FA09F8AB14A34EE7D78EB26752F8  Setup_LANMessenger_win7_81_v1.65.exe
```
