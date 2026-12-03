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
