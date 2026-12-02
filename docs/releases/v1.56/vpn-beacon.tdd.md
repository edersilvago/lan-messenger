# Evidência TDD — menos tráfego de beacon na VPN v1.56

## Problema

O loop de beacon enviava unicast dirigido para todos os IPs das faixas de rede
a cada 4 segundos. Com faixas tipo `10.0.0.1-10.0.0.254` e
`192.168.30.1-192.168.30.254` (~508 alvos) e vários clientes na VPN, cada PC
enviava centenas de pacotes UDP desnecessários por minuto, sobrecarregando o
link e deixando a rede lenta.

## Falha reproduzida

Commit RED: `dc100da`.

O teste confirmou que não existia controle de quais IPs o beacon periódico
atinge:

```text
AttributeError: 'Discovery' object has no attribute '_beacon_targets'
```

## Correção

Commit GREEN: `90d23f2`.

- `Discovery._beacon_targets(full_scan=False)` retorna somente peers já
  conhecidos (online), não toda a faixa.
- `Discovery._beacon_targets(full_scan=True)` reserva a varredura completa para
  ciclos esporádicos (a cada 30 beacons, ~2 minutos).
- O encontro inicial ao abrir o app continua sondando toda a faixa (`_send_ping`).
- Protocolo P2P, presença, mensagens e transferências permanecem inalterados.

## Validação focal

```text
OK timeout 60s + beacon rápido
TESTE PRESENCE: PASSOU
```

O teste focal passou no Python 3.13 e no Python 3.8.

## Validação completa

- Python 3.13.15: 31 suítes passaram.
- Python 3.8.10: 31 suítes passaram.
