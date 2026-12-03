# Evidência TDD — tela de massa organizada v1.60

## Problema

Quando “Incluir usuários offline” estava desmarcado, grupos só com contatos
offline apareciam com “(0)” e nenhum membro listado, deixando a tela de envio
em massa desorganizada com grupos vazios.

## Correção

- Quando `include_off=False`, grupos sem membros online são filtrados antes de
  renderizar, evitando grupos vazios com “(0)”.
- A lista permanece sempre limpa e organizada, independente da opção
  “Incluir usuários offline”.
- Quando o checkbox está marcado, grupos com apenas offline continuam
  aparecendo com seus membros listados normalmente.

## Validação focal

```text
OK grupos sem membros online são removidos quando offline não inclui
OK massa pode incluir contatos offline
TESTE PRODUCTION FIXES: PASSOU
```

O teste focal passou no Python 3.13 e no Python 3.8.

## Validação completa

- Python 3.13.15: 31 suítes passaram.
- Python 3.8.10: 31 suítes passaram.
