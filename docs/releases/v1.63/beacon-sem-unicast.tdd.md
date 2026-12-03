# Evidência TDD — correção crítica de rede (beacon na VPN) v1.63

## Problema

O beacon periódico enviava unicast UDP para todos os peers conhecidos a cada
4 segundos. Com dezenas de clientes na VPN, cada PC disparava centenas de
pacotes UDP por minuto, saturando o link e derrubando a VPN e a internet em
toda a empresa.

## Falha reproduzida

O teste confirmou que o beacon periódico ainda enviava unicast para peers
conhecidos, gerando tráfego excessivo na VPN.

## Correção

Commit GREEN.

- O beacon periódico NÃO envia mais unicast para colegas (apenas broadcast local).
- O ping periódico NÃO envia mais para todos os contatos, só para peers
  ausentes (sinal fraco, acima de STALE_WARN_AGE).
- Isso elimina praticamente todo o tráfego UDP periódico que derrubava a VPN
  e a internet em redes com muitos clientes.
- O encontro inicial ao abrir o app continua imediato (varredura completa das
  faixas a cada ~2 minutos).
- Cada cliente continua anunciando seu próprio beacon; os demais recebem
  normalmente.

## Validação focal

```text
OK ping inicial só envia broadcast local (não varre faixas)
OK ping periódico só para peers ausentes (stale)
TESTE PRESENCE: PASSOU
```

O teste focal passou no Python 3.13 e no Python 3.8.

## Validação completa

- Python 3.13.15: 31 suítes passaram.
- Python 3.8.10: 31 suítes passaram.
- Build moderno (Python 3.13 + PyInstaller 6.22.3) iniciado sem `_MEI`; versão `1.63`.
- Build legado (Python 3.8 + PyInstaller 5.13.2) iniciado sem `_MEI`; versão `1.63`.
- Inno Setup 6.7.3 compilou os dois instaladores.

SHA-256:

```text
A356ECE6B8F22CC771DB5603E5442DAE8AA20123C9896AEF3688F86498E94148  Setup_LANMessenger_win10_11_v1.63.exe
65EF7020BAB143A109C32AD8D8B76CCB0B71C0DFE0EB22069D6EFE670F715E9D  Setup_LANMessenger_win7_81_v1.63.exe
```
