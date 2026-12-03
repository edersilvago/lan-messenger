# Evidência TDD — tela de envio em massa redesignada v1.58

## Problema

A tela “Enviar Mensagem em Massa” ficava com texto e destinatários na mesma
coluna, exigindo rolagem excessiva. Não havia um seletor rápido para marcar
todos/nenhum/online/offline de uma vez, diferentemente do Softros LAN Messenger.

## Falha reproduzida

O teste focal confirma o seletor Todos / Nenhum / Online / Offline e a
inclusão de contatos offline na massa.

## Correção

- Tela dividida: texto da mensagem à esquerda, destinatários à direita com
  rolagem própria.
- Botão “Selecionar” com dropdown: Todos, Nenhum, Online, Offline.
- Checkbox “Incluir usuários offline” mantido (envio para offline via fila
  local).
- Seleção por grupo e por contato individual preservada.

## Validação focal

```text
OK massa pode incluir contatos offline
OK seletor Todos/Nenhum/Online/Offline da massa
TESTE PRODUCTION FIXES: PASSOU
```

O teste focal passou no Python 3.13 e no Python 3.8.

## Validação completa

- Python 3.13.15: 31 suítes passaram.
- Python 3.8.10: 31 suítes passaram.
