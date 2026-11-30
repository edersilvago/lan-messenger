# Evidência TDD — autostart confiável v1.50

## Falha reproduzida

Commit RED: `1968082`.

O teste confirmou três lacunas:

- `Settings.autostart` começava desativado;
- os instaladores não registravam a inicialização;
- não existia reparo para comando ausente ou antigo.

Falha esperada:

```text
AttributeError: module 'lan_messenger.autostart' has no attribute 'ensure_enabled'
```

## Correção

Commit GREEN: `9a63e56`.

- `ensure_enabled()` cria ou corrige `HKCU\Software\Microsoft\Windows\CurrentVersion\Run`.
- `reconcile()` migra instalações antigas uma vez e preserva escolhas futuras.
- `--register-autostart` roda com `runasoriginaluser` nos dois instaladores.
- A aplicação reconcilia a preferência em cada abertura.

## Validação focal

```text
OK autostart cria e repara comando antigo
OK instalação nova ativa autostart por padrão
OK instaladores registram inicialização no usuário original
TESTE TRAY AUTOSTART: PASSOU
```

## Validação completa

- Python 3.13.15: 31 suítes passaram.
- Python 3.8.10: 31 suítes passaram.
- PyInstaller 6.22.3 gerou o executável Windows 10/11 com versão `1.50`.
- PyInstaller 5.13.2 gerou o executável Windows 7/8.1 com versão `1.50`.
- Inno Setup 6.7.3 compilou os dois instaladores.

SHA-256:

```text
83298CFF219A95319782289755C3D9C00A9D1CCB4D8FDCBAF3E5819C93E835C1  Setup_LANMessenger_win10_11_v1.50.exe
89AAFA86F8678B3FA1C8FA1D675270F1A7E36721168678AC2EC70E73C86EDC90  Setup_LANMessenger_win7_81_v1.50.exe
```
