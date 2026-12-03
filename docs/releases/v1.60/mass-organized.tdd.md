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
- Build moderno (Python 3.13 + PyInstaller 6.22.3) iniciado sem `_MEI`; versão `1.60`.
- Build legado (Python 3.8 + PyInstaller 5.13.2) iniciado sem `_MEI`; versão `1.60`.
- Inno Setup 6.7.3 compilou os dois instaladores.

SHA-256:

```text
DA1649FE485F9AE165A9A4ED69F2B34221CEE660602AAA87E097105D7C946C51  Setup_LANMessenger_win10_11_v1.60.exe
5F7C282C22A6E853B7AC61B8AFC8752372D5A3383FB97A50AC39BC1B78BD0D5A  Setup_LANMessenger_win7_81_v1.60.exe
```
