# Evidência TDD — recuperação de presença TCP v1.67

## Comportamento

- Contatos conhecidos offline entram na fila de confirmação TCP.
- Hello TCP válido recupera contato sem depender de beacon UDP.
- Mensagem TCP entregue confirma atividade do contato.
- O limite de sondagem é 32 contatos por ciclo.
- Nenhuma porta, regra de firewall, faixa ou varredura LAN foi alterada.

## Validação

```text
python -m lan_messenger.test_tcp_presence
python -m lan_messenger.test_presence
python -m lan_messenger.test_bubbles
python -m lan_messenger.test_reply
C:\Python38\python.exe -m lan_messenger.test_tcp_presence
C:\Python38\python.exe -m lan_messenger.test_presence
C:\Python38\python.exe -m lan_messenger.test_bubbles
C:\Python38\python.exe -m lan_messenger.test_reply
```

Todos os testes passaram em Python 3.13 e Python 3.8.
