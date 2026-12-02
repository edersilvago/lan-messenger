# Evidência TDD — navegação por inicial no grupo v1.53

## Falha reproduzida

Commit RED: `0449da2`.

O teste confirmou que não existia uma regra para localizar o primeiro contato
de um grupo pela letra inicial:

```text
AttributeError: module 'lan_messenger.app_gui' has no attribute 'first_group_contact'
```

## Correção

Commit GREEN: `f11ac10`.

- Clicar no grupo mantém o grupo como contexto da navegação.
- Digitar uma letra seleciona o primeiro nome correspondente.
- A comparação ignora maiúsculas, minúsculas e acentos.
- O grupo abre automaticamente quando está recolhido.
- A lista rola para exibir o contato encontrado.
- Campos de entrada e combinações com Ctrl ou Alt permanecem intactos.

## Validação focal

```text
OK digitação no grupo encontra primeiro contato pela inicial
TESTE PRODUCTION FIXES: PASSOU
```

O teste focal passou no Python 3.13 e no Python 3.8.

## Validação completa

- Python 3.13.15: 31 suítes passaram.
- Python 3.8.10: 31 suítes passaram.
- PyInstaller 6.22.3 gerou o executável Windows 10/11 com versão `1.53`.
- PyInstaller 5.13.2 gerou o executável Windows 7/8.1 com versão `1.53`.
- Inno Setup 6.7.3 compilou os dois instaladores.

SHA-256:

```text
3BE8256C733B04E8758F6E58FA9391D8DA98A824D68C137FB58F64A5A49F12E5  Setup_LANMessenger_win10_11_v1.53.exe
F8D7BDBD04008DDABEFD6FC872AE4F386D57D9652466D3DB6AEBE5083938CDF3  Setup_LANMessenger_win7_81_v1.53.exe
```
