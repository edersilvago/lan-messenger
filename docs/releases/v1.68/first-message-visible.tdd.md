# Evidência TDD — primeira mensagem visível v1.68

## Comportamento

- Mensagem recebida abre conversa e aparece imediatamente.
- Histórico recente desativado não remove primeira mensagem.
- Histórico que já contém mensagem não cria duplicata.

## Validação

```text
python -m lan_messenger.test_production_fixes
C:\Python38\python.exe -m lan_messenger.test_production_fixes
```

Ambos passaram, incluindo o caso `OK primeira mensagem aparece sem histórico recente`.
