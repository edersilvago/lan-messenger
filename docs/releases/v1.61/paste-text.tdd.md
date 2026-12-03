# Evidência TDD — colar texto como texto na conversa v1.61

## Problema

Ao copiar texto do Word, Excel, Notepad, navegador ou outro local e colar
(Ctrl+V) na janela de conversa, o conteúdo era enviado como print/imagem PNG
em vez de texto da mensagem.

## Causa

`Discovery._on_paste` verificava primeiro se havia imagem no clipboard
(`ImageGrab.grabclipboard()`). Como o Word/Excel colocam imagem miniatura
juntamente com o texto, a imagem era detectada primeiro e o texto era
descartado.

## Correção

- `App._on_paste` agora lê o texto do clipboard primeiro (`clipboard_get`).
- Se houver texto, insere no campo de entrada da conversa e retorna `"break"`.
- Só trata como imagem (print) quando não há texto no clipboard.
- Protocolo P2P, SQLite, mensagens, notificações, transferências e regras de
  negócio permanecem inalterados.

## Validação focal

```text
OK colar texto da area de transferencia cola como texto
OK colar sem texto nao insere nada
TESTE PRODUCTION FIXES: PASSOU
```

O teste focal passou no Python 3.13 e no Python 3.8.

## Validação completa

- Python 3.13.15: 31 suítes passaram.
- Python 3.8.10: 31 suítes passaram.
- Build moderno (Python 3.13 + PyInstaller 6.22.3) iniciado sem `_MEI`; versão `1.61`.
- Build legado (Python 3.8 + PyInstaller 5.13.2) iniciado sem `_MEI`; versão `1.61`.
- Inno Setup 6.7.3 compilou os dois instaladores.

SHA-256:

```text
12C424A2AF04AB3A4D00709DD9650EADCFDC6685318D5095491CB9E2174F3C29  Setup_LANMessenger_win10_11_v1.61.exe
3CFD9B169D47A689873BCD3C3F5BCBB5B0AFC1602040F0549A26F86B67C280B5  Setup_LANMessenger_win7_81_v1.61.exe
```
