# Evidência TDD — lista sem piscar v1.51

## Falha reproduzida

Commit RED: `7ea6468`.

O teste simulou uma mudança estrutural na lista enquanto um contato permanecia
visível. A implementação não oferecia reconciliação incremental:

```text
AttributeError: type object 'App' has no attribute '_reconcile_roster'
```

O fluxo antigo destruía todos os filhos de `roster_box` antes de recriá-los.
Nesse intervalo, a área ficava vazia e piscava.

## Correção

Commit GREEN: `c6128af`.

- `_reconcile_roster()` reaproveita cabeçalhos e linhas existentes.
- Somente contatos e grupos realmente removidos são destruídos.
- Novos itens são inseridos sem limpar toda a lista.
- A ordem é ajustada com `pack(before=...)`.
- Linhas de grupos recolhidos usam `pack_forget()` e podem ser reaproveitadas.

## Validação focal

```text
OK presença atualiza linhas sem reconstruir toda a lista
OK mudança estrutural reaproveita lista sem quadro vazio
TESTE PRODUCTION FIXES: PASSOU
```

O teste focal passou no Python 3.13 e no Python 3.8.

## Validação completa

- Python 3.13.15: 31 suítes passaram.
- Python 3.8.10: 31 suítes passaram.
- PyInstaller 6.22.3 gerou o executável Windows 10/11 com versão `1.51`.
- PyInstaller 5.13.2 gerou o executável Windows 7/8.1 com versão `1.51`.
- Inno Setup 6.7.3 compilou os dois instaladores.

SHA-256:

```text
E611CD89C2F364C85BB0D6A5C425916966177512257BE55ED2F4D9EF7FD2A61E  Setup_LANMessenger_win10_11_v1.51.exe
72A65245FF8B2CE9E39C284B9CEFA182C7EBD821F03DFA56FEECD12688D2FB64  Setup_LANMessenger_win7_81_v1.51.exe
```
