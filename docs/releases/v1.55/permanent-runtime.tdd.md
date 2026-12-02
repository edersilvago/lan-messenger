# Evidência TDD — dependências em pasta permanente v1.55

## Falha reproduzida

Commit RED: `113742e`.

O instalador v1.54 concluía a cópia, mas o executável `onefile` tentava carregar
o runtime extraído em `%TEMP%\_MEI...`:

```text
Failed to load Python DLL
LoadLibrary: Não foi possível encontrar o módulo especificado.
```

O teste mostrou que os instaladores não copiavam uma árvore permanente de
dependências e os dois arquivos `.spec` ainda geravam executável `onefile`.

## Correção

Commit GREEN: `d6db34f`.

- Os dois builds usam `COLLECT` e `exclude_binaries=True`.
- O instalador copia executável e dependências recursivamente.
- `LANMessenger.exe` continua no mesmo caminho final.
- A DLL do Python deixa de ser carregada por uma pasta `_MEI` temporária.
- Autostart e atualização continuam apontando para o executável principal.

## Validação focal

```text
OK executáveis usam pasta permanente sem extração _MEI
OK instaladores registram inicialização no usuário original
TESTE UPDATES: PASSOU
TESTE TRAY AUTOSTART: PASSOU
```

Os testes focais passaram no Python 3.13 e no Python 3.8.

## Validação completa

- Python 3.13.15: 31 suítes passaram.
- Python 3.8.10: 31 suítes passaram.
- Build moderno iniciou com `python313.dll` e runtimes na pasta `_internal`.
- Build legado iniciou com `python38.dll` na pasta permanente.
- Nenhum dos executáveis extrai o runtime em `%TEMP%\_MEI...`.
- Inno Setup 6.7.3 compilou os dois instaladores com a árvore completa.

SHA-256:

```text
5F3AD15075B2F6177CCA8CEE44468B178012D53ABA5236E68F972C29B1CBFF3F  Setup_LANMessenger_win10_11_v1.55.exe
125B397EA557ACE0E5BDA486565878C802002C2609012EA61C933086CC766669  Setup_LANMessenger_win7_81_v1.55.exe
```
