# Evidência TDD — campo de pesquisa de contatos v1.54

## Falha reproduzida

Commit RED: `899226c`.

O teste confirmou que não existia filtro de grupos e contatos por trecho do
nome:

```text
AttributeError: module 'lan_messenger.app_gui' has no attribute 'filter_roster_groups'
```

## Correção

Commit GREEN: `13a67ee`.

- Campo “Pesquisar contato...” incluído abaixo dos atalhos.
- Filtro atualizado durante a digitação, sem exigir Enter.
- Busca por qualquer trecho do nome, sem diferença de caixa ou acento.
- Grupos sem correspondência ficam ocultos.
- Ausência de resultados mostra uma mensagem clara.
- Clique no contato limpa a pesquisa antes de deixar a lista livre novamente.
- Navegação invisível por inicial removida.

## Validação focal

```text
OK pesquisa filtra contatos por nome durante a digitação
TESTE PRODUCTION FIXES: PASSOU
```

O teste focal passou no Python 3.13 e no Python 3.8.

## Validação completa

- Python 3.13.15: 31 suítes passaram.
- Python 3.8.10: 31 suítes passaram.
- PyInstaller 6.22.3 gerou o executável Windows 10/11 com versão `1.54`.
- PyInstaller 5.13.2 gerou o executável Windows 7/8.1 com versão `1.54`.
- Inno Setup 6.7.3 compilou os dois instaladores.

SHA-256:

```text
6ED0A9AC5CEB6A2B0437C18672AA0198BBF41D9E5909911F302B24C2E02628EF  Setup_LANMessenger_win10_11_v1.54.exe
2B5AF4D157C185975C253CA00A0D4E161F681711E6C1834ECCC130B0125F6C82  Setup_LANMessenger_win7_81_v1.54.exe
```
