# LAN Messenger — P2P para rede local e VPN, sem servidor

Mensageiro instantâneo para Windows no estilo clássico LAN Messenger: descoberta de usuários por UDP, conversa e arquivos por TCP direto entre os PCs, criptografia opcional AES-256-GCM e histórico local em SQLite. Não usa servidor de mensagem — tudo é ponto a ponto.

Compatível com Windows 7 SP1 / 8 / 8.1 / 10 / 11 (64 bits), com instaladores dedicados por família de sistema.

## Destaques

- **Lista de usuários viva**: beacon UDP a cada 4s + presença de reforço via TCP a cada ~10s (sobrevive a quedas de VPN sem reiniciar) + cache da última sessão.
- **Conversa em balões**: estilo WhatsApp (enviadas em verde à direita, recebidas em branco à esquerda), carimbo `HH:MM:SS`, separadores de data, tique de entrega e emojis.
- **Arquivos por cartão**: selo da extensão, nome, hora e "Abrir pasta"; recebidos organizados em `inbox/<Remetente>/`.
- **Grupos por departamento**: agregação automática + grupos manuais, mensagem em massa com checkboxes por grupo.
- **Criptografia PSK**: AES-256-GCM no texto do chat e nos blocos de arquivo (64 KB) quando a chave é distribuída entre os PCs.
- **Tray, status e autostart**: minimiza para a bandeja, status Disponível/Ocupado/Ausente que viaja no beacon, iniciar com o Windows.
- **Notificações toast + menções**: aviso nativo do Windows 10/11 (clique traz o app à frente; Win7 usa o balão da bandeja) e `@nome` na conversa em grupo destaca quem foi mencionado.
- **Links clicáveis**: URLs `http(s)://` e `www.` nas mensagens abrem no navegador (v1.27).
- **Responder mensagem**: botão direito no balão ou duplo-clique na mensagem → citação dentro do enviado (barra verde, autor + trecho), estilo WhatsApp (v1.30/v1.31).
- **Texto proporcional à janela**: a quebra do balão segue 75% da largura da conversa (300–1200 px) e se reajusta ao redimensionar (v1.32).
- **Conversa estável**: correção definitiva da recursão Tk ao abrir ou rolar mensagens antigas (v1.33).
- **Layout da conversa**: texto usa 94% da largura, citação fica compacta e abrir/maximizar não deixa o histórico em branco (v1.34).
- **Fonte responsiva**: Normal/Grande/Extra grande alteram imediatamente todo o texto das conversas 1-1 e em grupo, inclusive balões abertos (v1.35).
- **Fonte em px**: digite qualquer tamanho entre 8 e 32 px, com prévia e aplicação imediatas; configurações antigas são migradas (v1.36).
- **Envio sem trava**: ENTER não espera a rede; a mensagem entra na fila e o envio ocorre em segundo plano, com status no rodapé (v1.37).
- **Foco ao clicar**: clique em área livre da conversa leva o cursor ao campo de texto (v1.37).
- **Nova versão**: ao abrir, o app consulta o GitHub silenciosamente e avisa se houver release mais nova (v1.37).
- **Foco real**: abrir conversa ou receber mensagem traz janela e cursor ao campo de texto (v1.38).
- **Quebra automática**: palavras longas sem espaço quebram automaticamente nos balões (v1.39).
- **Emoticons**: atalhos como `:)`, `<3`, `:D` viram emoji após envio (v1.39).
- **Ajuda com atualização**: tela Ajuda indica quando há nova versão e oferece download (v1.40).
- **Exportar/importar grupos**: Configurações dos Grupos exporta e importa organização em JSON (v1.40).
- **Renomear grupo por F2**: clicar no grupo seleciona e F2 renomeia (v1.40).
- **Sobre com atualização**: tela Sobre verifica nova versão, baixa e instala silenciosamente (estilo Firefox) (v1.41).
- **Exportar/importar grupos com contatos**: a exportação também salva os dados dos contatos para organizar ao importar em outro cliente (v1.42).
- **Reabrir após atualização**: o instalador reabre o LAN Messenger ao terminar a atualização silenciosa (v1.43).
- **Estabilidade em produção**: lista não pisca a cada mudança de presença; histórico recente permanece visível e mensagens repetidas não duplicam (v1.44).
- **Conversas mais rápidas**: histórico renderiza em lotes e a janela abre centralizada no monitor da janela principal (v1.44).
- **Mensagem recebida visível**: a conversa sempre abre no centro do monitor e pisca na barra de tarefas, além do toast (v1.45).
- **Histórico diário na conversa**: a janela mostra somente mensagens do dia atual; dias anteriores permanecem no Histórico (v1.45).
- **Modo foco**: escolha “Somente piscar na barra de tarefas” para receber mensagens sem abrir conversa ou toast (v1.46).
- **Atualização direta**: o aviso de nova versão pergunta se deseja atualizar e inicia a instalação após confirmação (v1.46).
- **Atualização sem bloqueio**: o app encerra antes da instalação; o instalador elimina processos residuais sem exibir erro de arquivos em uso (v1.47).
- **Alerta persistente**: no modo foco, o botão da conversa pisca até o usuário abrir a janela (v1.47).
- **Atualizador coordenado**: um auxiliar externo encerra o LAN Messenger, instala, confirma a reabertura e remove os temporários (v1.48).
- **Ajuda atualiza diretamente**: o botão “Atualizar agora” usa o mesmo processo confiável do aviso inicial e da tela Sobre (v1.48).
- **Instalação visível**: atualização mostra a janela de progresso do instalador, sem exigir interação no assistente (v1.49).
- **Falha recuperável**: o app só fecha após confirmar o auxiliar; se a instalação falhar, a versão anterior reabre e o log fica preservado (v1.49).
- **Inicialização automática confiável**: instalações novas ativam o início com o Windows; atualizações reparam entradas ausentes ou com caminho antigo (v1.50).
- **Lista sem piscar**: mover contatos, reorganizar grupos ou receber mudanças estruturais reaproveita as linhas existentes, sem apagar toda a janela (v1.51).
- **Ausência automática reversível**: o status volta para Disponível quando teclado ou mouse do computador detecta atividade; estados manuais permanecem intactos (v1.52).
- **Navegação por inicial**: selecione um grupo e digite uma letra para ir ao primeiro contato cujo nome começa por ela (v1.53).
- **Pesquisa de contatos**: digite parte do nome no campo abaixo dos atalhos para filtrar a lista; o campo limpa ao abrir a conversa (v1.54).
- **Instalação sem extração temporária**: dependências ficam na pasta do aplicativo, evitando falhas ao carregar `python313.dll` em `_MEI` (v1.55).
- **Menos tráfego na VPN**: o beacon periódico anuncia somente para colegas já conhecidos; a varredura completa de todas as faixas ocorre apenas a cada ~2 minutos (v1.56).
- **Envio em massa para offline**: checkbox “Incluir usuários offline” na tela de mensagem em massa; a mensagem fica na fila local e é entregue quando o contato voltar (v1.57).
- **Tela de massa redesignada**: texto à esquerda, destinatários à direita com botão “Selecionar” (Todos / Nenhum / Online / Offline) (v1.58).
- **Tela única de massa**: a mesma tela é usada de qualquer lugar (grupo, contato, menu principal); a flag do grupo marca todos os membros e os offline aparecem para envio (v1.59).
- **Tela de massa organizada**: grupos sem membros online são ocultados quando “Incluir usuários offline” está desmarcado, evitando grupos vazios com “(0)” e deixando a lista sempre limpa (v1.60).
- **Colar texto como texto**: Ctrl+V na conversa cola texto de Word/Excel/Notepad/navegador; apenas prints de tela (sem texto) viram imagem (v1.61).
- **Correção crítica de rede (beacon na VPN)**: o beacon periódico não envia mais unicast para colegas (apenas broadcast local), eliminando tráfego UDP que derrubava a VPN e a internet em redes com muitos clientes (v1.62).
- **Ping periódico só para peers ausentes**: o app não envia mais ping para todos os contatos, só para quem não responde mais (sinal fraco), reduzindo ainda mais o tráfego na VPN (v1.63).
- **Copiar mensagens**: botão direito em qualquer mensagem recebida ou enviada copia seu texto para a área de transferência (v1.64).
- **Selecionar mensagens**: arraste sobre qualquer parte do texto do balão e use Ctrl+C; links permanecem clicáveis (v1.65).
- **Carimbo alinhado ao sentido**: mensagens recebidas mostram hora à esquerda; mensagens enviadas mostram hora à direita (v1.66).
- **Presença resiliente**: contatos conhecidos podem ser recuperados por TCP quando UDP falha, sem varrer a rede (v1.67).
- **Primeira mensagem visível**: conversa aberta por mensagem recebida não perde primeira mensagem quando histórico recente está desativado (v1.68).
- **Balões compactos e indicador de digitação**: mensagens seguem alinhamento estilo WhatsApp e mostram quando contato está escrevendo (v1.69).
- **Digitação contínua**: indicador permanece ativo durante textos longos e desaparece ao parar ou enviar (v1.70).
- **Emojis ampliados**: caixa redimensionável com opção para abrir catálogo amplo de emojis (v1.71).
- **Catálogo sem travamento**: emojis amplos carregam em lotes e mantêm janela responsiva (v1.72).
- **Arraste amplo**: arquivos podem ser arrastados para qualquer área da conversa (v1.73).
- **Aviso de envio pendente**: fechar conversa avisa sobre mensagens não entregues e arquivos em envio (v1.74).
- **Balões responsivos**: quebra entre palavras e largura adaptada com 20% de margem por lado (v1.75).
- **Balões ampliados**: largura máxima aumentada para 68% da conversa (v1.76).
- **Histórico organizado**: usuários aparecem em ordem alfabética pelo nome (v1.77).
- **Envio de pastas**: botão `Pasta...` compacta a pasta em ZIP e envia sua estrutura (v1.78).
- **Envio direto de pastas**: arquivos são transferidos individualmente, mantendo subpastas (v1.79).
- **Idiomas**: altere interface para Português (Brasil), English (US) ou Español (v1.80).
- **Paletas de cores**: escolha entre seis paletas em Configurações > Geral (v1.81).
- **Mensagem para contato offline**: a mensagem fica na fila local e sai sozinha quando o colega aparece online (marca `(pendente)` vira tique) - o remetente precisa estar com o app aberto (v1.29).
- **Log de erros**: falhas internas vão para `%APPDATA%\LANMessenger\logs\crash.log` com data, hora e traceback; aviso no rodapé e botão para abrir a pasta (v1.28).
- **Instaladores versionados**: Inno Setup gera `Setup_LANMessenger_win10_11_vX.Y.exe` e `Setup_LANMessenger_win7_81_vX.Y.exe` com firewall e desinstalação completos.

## Início rápido (desenvolvedor)

```bash
git clone https://github.com/edersilvago/lan-messenger.git
cd lan-messenger
pip install -r lan_messenger/requirements.txt
python -m lan_messenger.app_gui
```

Em outro PC da mesma rede (ou outra instância com `--add-peer`), o colega aparece na lista em ~5s. Guia de teste em 2 PCs, VPN e criptografia: [`docs/INSTALACAO.md`](docs/INSTALACAO.md).

## Documentação

| Documento | Conteúdo |
|---|---|
| [Instalação e uso](docs/INSTALACAO.md) | Instaladores, portas/firewall, VPN entre redes, chave de criptografia |
| [Arquitetura](docs/ARQUITETURA.md) | Protocolo, descoberta, presença TCP, criptografia, threading da UI |
| [Build e release](docs/BUILD-E-RELEASE.md) | PyInstaller (3.13 e 3.8), Inno Setup, checklist de versão |
| [Solução de problemas](docs/SOLUCAO-DE-PROBLEMAS.md) | Lista vazia, UDP bloqueado, VPN sem rota, portas em uso |
| [Histórico de versões](docs/HISTORICO-DE-VERSOES.md) | Changelog completo v1.0 → atual |
| [Privacidade na rede](docs/PRIVACIDADE.md) | O que circula em claro e o que é selado |

## Telas

As telas abaixo mostram fluxo principal, configuração, VPN, perfil, conversa,
mensagem em massa e ajuda. Os nomes dos usuários foram borrados.

| Tela | Prévia |
|---|---|
| Janela principal | [![Janela principal](docs/images/janela-principal.png)](docs/images/janela-principal.png) |
| Conversa | [![Conversa](docs/images/janela-conversa.png)](docs/images/janela-conversa.png) |
| Mensagem em massa | [![Mensagem em massa](docs/images/janela-envio-massa.png)](docs/images/janela-envio-massa.png) |
| Configurações | [![Configurações](docs/images/configuracoes.png)](docs/images/configuracoes.png) |
| Faixas de rede VPN | [![Faixas de rede VPN](docs/images/faixa-rede.png)](docs/images/faixa-rede.png) |
| Informações pessoais | [![Informações pessoais](docs/images/informacoes-pessoais.png)](docs/images/informacoes-pessoais.png) |
| Ajuda | [![Ajuda](docs/images/ajuda.png)](docs/images/ajuda.png) |

## Portas

| Serviço | Proto | Porta |
|---|---|---|
| Descoberta (beacon) | UDP | 50000 |
| Chat | TCP | 50001 |
| Arquivos | TCP | 50002 |
| Instância única (lock) | TCP | 50009 (localhost) |

## Limites do P2P puro (por arquitetura)

- **Sem entrega garantida**: a fila local guarda mensagens para contatos offline, mas só entrega se o remetente estiver com o app aberto quando o destinatário voltar. Sem servidor, nada é entregue com os dois desligados.
- **Beacons em claro**: presença, nome e departamento circulam sem criptografia; texto do chat e blocos de arquivo usam AES-256-GCM quando há chave. Detalhes em [`docs/PRIVACIDADE.md`](docs/PRIVACIDADE.md).

## Licença

[MIT](LICENSE)
