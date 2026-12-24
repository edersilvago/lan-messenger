# Histórico de versões

Versão atual: **v1.81**. Cada versão traz mudanças visíveis ao usuário; o backend só foi reconstruído visualmente em v1.17 (CustomTkinter), sem alterar protocolo nem regras.

## v1.81 — paletas de cores
- Seis paletas configuráveis em Configurações > Geral.
- Paletas aplicadas a balões, status, links e citações.
- Preferência persistida em `settings.json`.

## v1.80 — idiomas da interface
- Interface disponível em Português (Brasil), English (US) e Español.
- Idioma pode ser alterado em Configurações > Geral > Idioma.
- Preferência é persistida e aplicada imediatamente.

## v1.79 — envio direto de pastas
- Arrastar uma pasta inicia transferência dos arquivos individuais.
- Estrutura de subpastas é recriada no destino.
- O envio não compacta a pasta em ZIP.

## v1.78 — envio de pastas
- Botão `Pasta...` empacota pasta selecionada em ZIP.
- Estrutura, subpastas e pastas vazias são preservadas.
- ZIP temporário é removido após conclusão ou falha do envio.

## v1.77 — histórico em ordem alfabética
- Lista de usuários ordenada pelo nome exibido.
- Comparação ignora maiúsculas e minúsculas.
- IP desempata nomes iguais.

## v1.76 — balões ampliados
- Balões ocupam até 68% da largura da conversa.
- A proporção vale para qualquer tamanho e redimensionamento da janela.

## v1.75 — balões responsivos
- Texto quebra entre palavras, sem separar palavras comuns.
- Balões ocupam até 60% da conversa.
- A largura acompanha todo redimensionamento da janela.

## v1.74 — aviso de envio pendente
- Fechar conversa avisa quando há mensagens não entregues.
- Fechar conversa avisa quando há arquivos ainda em envio.
- Cancelar fechamento preserva janela e transferência.

## v1.73 — arraste de arquivos em toda conversa
- Janela, histórico, balões, barra e controles aceitam arquivos arrastados.
- Envio continua usando mesma validação e fluxo do botão de arquivos.

## v1.72 — catálogo de emojis sem travamento
- Catálogo amplo renderiza em lotes de 80 botões.
- Janela permanece responsiva durante carregamento.
- Alternância para emojis básicos cancela renderização pendente.

## v1.71 — caixa de emojis ampliada
- Caixa de emojis pode ser redimensionada.
- Botão “Todos os emojis” abre catálogo Unicode amplo.
- Botão “Emojis básicos” retorna à grade rápida.

## v1.70 — indicador contínuo de digitação
- Heartbeat TCP mantém aviso ativo durante textos longos.
- Aviso desaparece quando contato apaga texto, envia mensagem ou fica sem sinal.

## v1.69 — balões compactos e indicador de digitação
- Balões recebidos ficam à esquerda e enviados à direita.
- Mensagens curtas usam largura compacta.
- Textos longos quebram proporcionalmente à janela.
- Indicador TCP mostra quando contato está escrevendo.

## v1.68 — primeira mensagem visível na conversa
- Primeira mensagem recebida aparece quando app abre conversa automaticamente.
- Histórico recente desativado não descarta mensagem recebida.
- Histórico carregado não duplica mensagem já renderizada.
- Protocolo, persistência e rede permanecem inalterados.

## v1.67 — presença resiliente sem ampliar tráfego
- Hello TCP recupera contatos conhecidos já marcados offline.
- Mensagem TCP entregue confirma presença e mantém contato online.
- O tempo local de recebimento separa presença real do relógio remoto.
- Cada ciclo testa no máximo 32 contatos conhecidos.
- Não altera portas, firewall, faixas, broadcast, protocolo ou persistência.

## v1.66 — carimbo alinhado ao sentido da mensagem
- Mensagens recebidas mostram carimbo à esquerda.
- Mensagens enviadas mostram carimbo à direita.
- O tique de entrega continua apenas nas mensagens enviadas.
- Protocolo P2P, SQLite, mensagens, notificações, transferências e regras de negócio permanecem inalterados.

## v1.65 — seleção parcial de mensagens
- O texto dos balões recebidos e enviados pode ser selecionado com o mouse.
- `Ctrl+C` copia somente trecho selecionado para a área de transferência.
- Links continuam clicáveis dentro do texto selecionável.
- Botão direito continua oferecendo **Copiar** para copiar mensagem inteira.
- Protocolo P2P, SQLite, mensagens, notificações, transferências e regras de negócio permanecem inalterados.

## v1.64 — copiar texto das mensagens
- Botão direito em mensagens recebidas ou enviadas mostra a opção **Copiar**.
- O texto integral da mensagem vai para a área de transferência do Windows.
- Mensagens com links, emojis e citações continuam copiando apenas o texto da mensagem.
- Protocolo P2P, SQLite, mensagens, notificações, transferências e regras de negócio permanecem inalterados.

## v1.63 — correção crítica de rede (beacon e ping periódico na VPN)
- O beacon periódico NÃO envia mais unicast para colegas (apenas broadcast local).
- O ping periódico NÃO envia mais para todos os contatos, só para peers ausentes (sinal fraco).
- Isso elimina praticamente todo o tráfego UDP periódico que derrubava a VPN e a internet em redes com muitos clientes.
- O encontro inicial ao abrir o app continua imediato (varredura completa das faixas a cada ~2 minutos).
- Cada cliente continua anunciando seu próprio beacon; os demais recebem normalmente.
- Protocolo P2P, SQLite, mensagens, notificações, transferências e regras de negócio permanecem inalterados.

## v1.61 — colar texto como texto na conversa
- Ctrl+V na janela de conversa cola texto da área de transferência (Word, Excel, Notepad, navegador etc.) como texto da mensagem.
- Apenas quando não há texto no clipboard (ex.: print de tela) o conteúdo vira imagem/PNG.
- Protocolo P2P, SQLite, mensagens, notificações, transferências e regras de negócio permanecem inalterados.

## v1.60 — tela de massa organizada
- Quando “Incluir usuários offline” está desmarcado, grupos sem membros online são ocultados, evitando grupos vazios com “(0)” e deixando a lista sempre limpa.
- Tela única de massa usada de qualquer lugar (grupo, contato, menu principal).
- A flag do grupo marca ou desmarca todos os membros dele de uma vez.
- Com “Incluir usuários offline” marcado, os offline aparecem para envio e a mensagem fica na fila, entregue quando voltarem online.
- Protocolo P2P, SQLite, mensagens, notificações, transferências e regras de negócio permanecem inalterados.

## v1.59 — tela única de envio em massa
- Uma única tela de massa é usada de qualquer lugar (grupo, contato, menu principal).
- A flag do grupo marca ou desmarca todos os membros dele de uma vez.
- Com “Incluir usuários offline” marcado, os offline aparecem para envio e a
  mensagem fica na fila, entregue quando voltarem online.
- Protocolo P2P, SQLite, mensagens, notificações, transferências e regras de
  negócio permanecem inalterados.

## v1.58 — tela de envio em massa redesignada
- Texto da mensagem à esquerda, destinatários à direita com rolagem própria.
- Botão “Selecionar” com opções Todos / Nenhum / Online / Offline para marcar
  contatos rapidamente, com seleção por grupo e status.
- Checkbox “Incluir usuários offline” mantido.
- Protocolo P2P, SQLite, mensagens, notificações, transferências e regras de
  negócio permanecem inalterados.

## v1.57 — envio em massa para usuários offline
- Tela “Enviar Mensagem em Massa” ganha checkbox “Incluir usuários offline”.
- Quando marcado, contatos offline aparecem na lista e podem ser selecionados.
- A mensagem fica na fila local (SQLite) e é entregue automaticamente quando o
  contato volta online — o remetente só precisa deixar o app aberto.
- Protocolo P2P, SQLite, mensagens, notificações, transferências e regras de
  negócio permanecem inalterados.

## v1.56 — menos tráfego de beacon na VPN
- O beacon periódico anuncia somente para colegas já conhecidos (peers online).
- A varredura completa de todas as faixas de rede ocorre a cada ~2 minutos.
- Com isso, dezenas de clientes na VPN deixam de receber centenas de pacotes UDP
  desnecessários a cada 4 segundos.
- O encontro inicial ao abrir o app continua imediato (sonda toda a faixa).
- Protocolo P2P, SQLite, mensagens, notificações, transferências e regras de
  negócio permanecem inalterados.

## v1.55 — instalação sem falha de DLL temporária
- O aplicativo deixa de extrair `python313.dll` e dependências em `_MEI`.
- Executável e bibliotecas ficam na pasta permanente de instalação.
- A inicialização não depende mais do carregamento de DLLs pelo `%TEMP%`.
- O erro “Failed to load Python DLL” durante a conclusão foi eliminado.
- A mudança vale para os pacotes Windows 10/11 e Windows 7/8.1.
- Autostart, atualização, firewall e caminho de `LANMessenger.exe` permanecem.
- Protocolo P2P, SQLite, mensagens, notificações e transferências permanecem
  inalterados.

## v1.54 — campo de pesquisa de contatos
- Um campo de pesquisa ocupa o espaço entre os atalhos e a lista principal.
- A lista filtra contatos pelo nome a cada tecla, sem exigir Enter.
- A comparação aceita qualquer trecho e ignora maiúsculas, minúsculas e acentos.
- Somente grupos com contatos correspondentes permanecem visíveis.
- A pesquisa mostra “Nenhum contato encontrado.” quando não há resultado.
- Ao clicar no contato para conversar, o campo limpa e a lista volta completa.
- A navegação por inicial da v1.53 foi substituída pelo filtro visível.
- Protocolo P2P, SQLite, mensagens, notificações, transferências e regras de
  negócio permanecem inalterados.

## v1.53 — navegação de contatos pela inicial
- Após selecionar um grupo, digitar uma letra destaca o primeiro contato
  cujo nome começa por ela.
- A busca ignora maiúsculas, minúsculas e acentos.
- Grupos recolhidos abrem automaticamente para mostrar o contato encontrado.
- A lista rola somente quando o contato está fora da área visível.
- Digitação em campos de texto não aciona a navegação da lista.
- Protocolo P2P, SQLite, mensagens, notificações, transferências e regras de
  negócio permanecem inalterados.

## v1.52 — retorno automático para Disponível
- A inatividade usa o último evento global de teclado ou mouse do Windows.
- Após atividade no computador, Ausente automático volta para Disponível.
- Cliques e teclas dentro do LAN Messenger também restauram imediatamente.
- Receber uma mensagem não é mais contado como atividade do usuário.
- Ausente e Ocupado definidos manualmente continuam até o usuário alterá-los.
- Protocolo P2P, SQLite, mensagens, notificações, transferências e regras de
  negócio permanecem inalterados.

## v1.51 — lista de contatos sem piscar
- A lista não destrói mais todos os grupos e contatos quando sua estrutura muda.
- Contatos e cabeçalhos existentes são reaproveitados durante movimentações.
- Somente linhas realmente adicionadas ou removidas criam ou destroem widgets.
- Grupos recolhidos continuam ocultos sem perder suas linhas internas.
- Seleção, posição visual e organização permanecem estáveis durante a atualização.
- Protocolo P2P, SQLite, mensagens, notificações, transferências e regras de
  negócio permanecem inalterados.

## v1.50 — inicialização automática confiável
- Instalações novas ativam “Iniciar com o Windows” por padrão.
- Os dois instaladores registram o autostart no `HKCU` do usuário original,
  mesmo quando a instalação recebe elevação administrativa.
- A primeira execução após atualizar instalações antigas ativa e migra o
  padrão uma única vez.
- Cada abertura repara uma entrada ausente ou com caminho de versão antiga.
- Depois da migração, atualizações respeitam a opção desmarcada pelo usuário.
- O caminho de `LANMessenger.exe` permanece entre aspas no Registro.
- Protocolo P2P, SQLite, mensagens, notificações, transferências e regras de
  negócio permanecem inalterados.

## v1.49 — instalação visível e falha recuperável
- O instalador usa `/SILENT` em vez de `/VERYSILENT`.
- A janela de progresso fica visível sem exibir etapas interativas.
- O auxiliar cria uma confirmação de início antes de o aplicativo fechar.
- Se a confirmação não aparecer em cinco segundos, o LAN Messenger continua
  aberto e mostra erro no rodapé.
- O caminho do auxiliar é validado em diretórios com espaços.
- Após qualquer retorno do instalador, o auxiliar garante a reabertura.
- Em sucesso, temporários e log são removidos.
- Em falha, instalador e log são preservados para diagnóstico.
- Protocolo P2P, SQLite, transferências e regras de negócio permanecem
  inalterados.

## v1.48 — atualizador coordenado
- Após baixar o instalador, o aplicativo cria um auxiliar `.cmd` externo.
- O auxiliar espera o encerramento gracioso e executa
  `taskkill /F /IM LANMessenger.exe` para eliminar processo residual.
- Em seguida, executa o instalador correto silenciosamente e aguarda o fim.
- Se o instalador não reabrir o LAN Messenger, o auxiliar inicia o
  executável instalado.
- Instalador e auxiliar temporários são removidos no final.
- Aviso inicial, tela Sobre e tela Ajuda usam o mesmo fluxo.
- O botão da Ajuda agora é “Atualizar agora” e não abre a página web.
- Protocolo P2P, SQLite, transferências e regras de negócio permanecem
  inalterados.

## v1.47 — atualização sem bloqueio e alerta persistente
- O instalador é iniciado em processo separado após o download.
- O LAN Messenger encerra serviços, bandeja, descoberta e trava de
  instância antes da substituição dos arquivos.
- O instalador não usa o diálogo do Restart Manager.
- `PrepareToInstall` encerra toda a árvore residual de `LANMessenger.exe`
  antes de copiar arquivos.
- O instalador temporário se remove após concluir.
- O alerta usa o identificador da janela raiz do Windows.
- No modo foco, o botão da conversa pisca até a janela receber foco.
- Protocolo P2P, SQLite, transferências e regras de negócio permanecem
  inalterados.

## v1.46 — modo foco e atualização direta
- Configurações > Mensagens oferece “Somente piscar na barra de tarefas”.
- Nesse modo, mensagens 1-1 criam a conversa minimizada quando necessário.
- Conversas existentes não são restauradas e nenhum toast é exibido.
- A barra de tarefas pisca sem roubar foco; sons continuam conforme as
  preferências independentes da tela Eventos de Som.
- “Mostrar conversa em primeiro plano” preserva o comportamento da v1.45.
- O aviso de nova versão pergunta “Quer atualizar a sua versão agora?”.
- Ao confirmar, o aplicativo baixa o instalador correto e inicia a
  atualização silenciosa, sem abrir a página de Releases.
- Protocolo P2P, SQLite, transferências e regras de negócio permanecem
  inalterados.

## v1.45 — conversa visível e histórico diário
- Mensagens 1-1 sempre criam ou restauram a janela de conversa.
- A conversa é centralizada no monitor da janela principal e pisca na barra
  de tarefas quando não está focada. O toast continua disponível.
- A chamada de ativação da conversa foi corrigida para usar o objeto `App`.
- A janela mostra somente mensagens do dia local atual.
- Mensagens anteriores continuam preservadas no SQLite e disponíveis no
  Visualizador do Histórico e na busca.
- Índice SQLite por contato e data acelera a consulta sem migrar dados.
- Protocolo P2P, transferências e regras de negócio permanecem inalterados.

## v1.44 — estabilidade com muitos usuários
- A lista principal não é mais destruída e recriada quando apenas presença,
  cor ou seleção muda. Isso elimina o piscar contínuo com muitos usuários.
- A conversa carrega as 100 mensagens mais recentes em ordem cronológica.
- Reentregas do mesmo ID são ignoradas e a primeira mensagem que abre uma
  conversa não é adicionada duas vezes.
- O histórico visual é renderizado em lotes para a janela aparecer rápido.
- Novas conversas centralizam no monitor onde está a janela principal.
- Banco SQLite, protocolo P2P e regras de negócio permanecem compatíveis.

## v1.0 / v1.1 — base P2P estilo clássico
- Descoberta UDP, chat TCP direto, arquivos com sha256, presença, histórico local SQLite, instaladores.

## v1.2 — descoberta imediata
- Sonda ping ao abrir; firewall em todos os perfis; instalador idempotente (remove regras antes de criar).

## v1.3 — grupos e massa
- Ping no contato; massa com checkboxes por grupo; menu de grupo (mensagem para o grupo, conversa em grupo, renomear, novo, apagar, mover); grupo padrão Geral; arrastar/soltar arquivos; progresso com Cancelar e "Abrir pasta" no recebimento.

## v1.4 — AnyDesk/RustDesk
- Lembrança de posição/tamanho das janelas; Ping abre CMD com 5 disparos; IDs AnyDesk/RustDesk + conectar pelo menu; instalador fecha versão aberta; conversa sempre à frente em nova mensagem.

## v1.5 — update seguro
- Fechamento forçado no update (taskkill); massa fiel via botão direito no grupo; auto-detecção dos IDs; "Abrir pasta" no log; contato do suporte no Sobre.

## v1.6 / v1.7 — usabilidade
- Grupo não recolhe sozinho; "Abrir pasta" clicável; conversas 650x620 (mínimo 620x560); sons WAV; janelas com tamanho mínimo; massa responsiva (mínimo 760x460).

## v1.8 — bandeja
- Ícone no tray com a janela aberta; botões de status no rodapé e no menu do tray (manual não volta sozinho).

## v1.9 / v1.10 — informações do contato
- Hardware (CPU/RAM/disco); cores de status na lista; Ctrl+V envia print; janelas centralizadas; atalhos AnyDesk/RustDesk/Info na conversa; marcadores compatíveis com Win7; SO com build/versão nas Informações.

## v1.11 — presença estável
- Beacon 4s, timeout 60s, aviso de saída, "sinal fraco", "Visto há", lista sem piscar, trava anti-offline; Minhas Informações com OK sempre visível; Ajuda completa.

## v1.12 — histórico e status
- Histórico na conversa; status com regressiva (10s); versículo no Sobre; versão embutida no exe (Propriedades > Detalhes).

## v1.13 — identidade visual de status
- Botões de status coloridos (verde/vermelho/amarelo); setups com versão no nome.

## v1.14 — presença via TCP
- Lista volta sozinha após queda da VPN (sem reiniciar): confirmação TCP a cada ~10s; cache de colegas (`peers_cache.json`) para recuperação rápida.

## v1.15 — conversa em balões
- Recebidas à esquerda, enviadas à direita, data/hora embaixo; fonte acompanha Config > Mensagens.

## v1.16 — balões WhatsApp + cartões
- Enviadas em verde, recebidas em branco, hora dentro do balão, tique de entrega, separadores de data, anexos em cartão com "Abrir pasta".

## v1.17 — CustomTkinter
- Visual reconstruído em CustomTkinter (balões arredondados reais, botões e diálogos modernos); backend inalterado.

## v1.18 — temas
- Centralização e fim do histórico corrigidos; cores de status na lista; botão da pasta no chat; barra responsiva; temas Light/Dark/System em Config > Geral.

## v1.19 — refinamentos
- Centralização pós-layout; status com botões fixos no rodapé; grupos brancos no Dark; versão do colega nas Informações.

## v1.20 — status e relógio
- Status em linha própria (não espreme botões); status em português em tudo; HH:MM:SS nos balões; "Visto há" nunca negativo; tray sem duplicata.

## v1.21 — carimbo sempre visível
- Balões mostram HH:MM:SS sempre; opção de data oculta só as pílulas de data.

## v1.22 — cartão e histórico de arquivos
- Cartão de anexo tamanho de balão (largura fixa); arquivos enviados/recebidos entram no histórico com nome completo.

## v1.23 — menus e inbox
- Menu de botão direito na principal (Atualizar, Novo Grupo, Massa, Ocultar offline); recebidos em `inbox/<Remetente>/`.


## v1.43 — reabrir após atualização
- Ao atualizar (tela Sobre), o instalador reabre o LAN Messenger ao terminar
  a instalação silenciosa (removido `skipifsilent` do `[Run]` do Inno Setup).
- Janela antiga é fechada com segurança após a instalação.
- Backend P2P inalterado.
## v1.42 — exportar/importar grupos com contatos
- Exportar grupos e contatos agora também salva os dados dos contatos
  (nome, usuário, departamento, cargo, IDs AnyDesk/RustDesk, hardware,
  versão) para que, ao importar em outro cliente, tudo fique organizado.
- Ao importar, os dados são aplicados aos contatos já conhecidos na rede.
- Backend P2P inalterado.

## v1.41 — Sobre com atualização (estilo Firefox)
- Tela Sobre consulta o GitHub silenciosamente ao abrir.
- Sem novidade: mostra "Versão 1.41 (atualizada)."
- Com versão nova: mostra "Nova versão X disponível" + botão "Atualizar agora".
- Clicar em Atualizar baixa o instalador correto (win10_11/win7_81) e roda
  com /VERYSILENT (instalação silenciosa; fecha cópias abertas antes de instalar).
- Backend P2P inalterado.

## v1.40 — ajuda, grupos e organização
- Tela de Ajuda mostra indicador quando há nova versão disponível, com botão para baixar.
- Configurações dos Grupos permite exportar/importar organização em JSON (apelidos, ocultos, personalizados, ordem e vínculos).
- Clicar no nome do grupo seleciona o grupo e permite renomear com F2.

## v1.39 — quebra automática e emoticons
- Palavras longas sem espaço quebram automaticamente nos balões, sem estourar a conversa.
- Atalhos de texto viram emoji após envio: `:) :-) :( :-( :D :-D ;) ;-) :P :-P <3 :O :-O :/ :-/ :'( (y) (n)` (e variantes comuns).
- Conversão não altera URLs.

## v1.38 — foco real ao abrir conversas
- Ao abrir ou trazer uma conversa existente, a janela é desminimizada, trazida para frente e o campo de texto recebe foco em três tentativas (0, 60 e 180 ms), cobrindo atraso de mapeamento do Windows.
- Mensagens recebidas trazem a conversa para frente e focam a digitação automaticamente, sem depender de `keep_focus`.
- Clique em área livre continua focando o campo.

## v1.37 — envio sem travar a UI, foco e aviso de versão
- ENTER não executa mais ping, conexão TCP nem espera ACK na thread da UI. A mensagem é exibida e enfileirada na hora; o envio ocorre em segundo plano.
- Clique em área livre da conversa move o foco para o campo de texto.
- Ao iniciar, o app consulta o GitHub silenciosamente e avisa se houver release mais recente.
- Novo módulo `updates.py`, com comparação segura e URL validada.
 ## v1.36 — tamanho da fonte digitado em pixels
- As opções Normal/Grande/Extra grande foram substituídas por campo numérico em Configurações > Mensagens.
- Aceita qualquer número inteiro entre 8 e 32 px; valor inválido exibe aviso e não fecha a configuração.
- A prévia muda enquanto o usuário digita; ao confirmar, todas as conversas abertas atualizam imediatamente.
- Configurações antigas são migradas automaticamente: Normal → 9 px, Grande → 11 px, Extra grande → 13 px.

## v1.35 — tamanho da fonte aplicado à conversa
- Configurações > Mensagens > Tamanho da Fonte agora altera corpo das mensagens, links, autor, citações, horários, datas, avisos do sistema e cartões de anexo.
- A troca aplica imediatamente aos balões já abertos e também às novas mensagens, em conversas 1-1 e em grupo.
- Escala mantida: Normal 9 px, Grande 11 px e Extra grande 13 px; elementos auxiliares acompanham proporcionalmente.
- Testes responsivos cobrem largura mínima de 620 px, notebook 1366 px, Full HD 1920 px e 4K 3840 px.

## v1.34 — proporção completa e histórico sempre visível
- Balões de texto passam de 75% com teto de 1200 px para 94% da largura disponível, sem teto fixo; janela maximizada aproveita quase toda a conversa.
- Citação não depende mais da propagação de tamanho do `CTkFrame` (que mantinha 200 px): altura calculada de 48–80 px para 1–3 linhas, recalculada ao redimensionar.
- Ao abrir ou maximizar, o canvas recalcula o `scrollregion` em duas fases e restaura o fundo ou a posição anterior. Isso evita a conversa em branco.
- `<Configure>` ignora eventos dos widgets filhos, reduzindo reprocessamento e instabilidade de layout.

## v1.33 — correção definitiva da recursão ao abrir conversas
- Removidas todas as chamadas `update_idletasks()` dos callbacks de centralização e rolagem. Elas podiam reexecutar o próprio `after` ativo antes de a trava anterior entrar.
- `center_soon` não usa mais `<Map>` nem `after_idle`: agenda uma única centralização após 80 ms.
- `scroll_end` agenda uma única rolagem após 60 ms e cancela pedido anterior, evitando centenas de callbacks ao carregar histórico.
- Teste de regressão garante que `center_window` não chama `update_idletasks`, e que `center_soon` não registra `<Map>`.

## v1.32 — texto proporcional à janela
- Quebra do balão calculada pela largura real da janela (75%, entre 300 e 1200 px) em vez dos 380 px fixos: janela pequena acompanha a tela; maximizada usa quase toda a linha.
- Ao redimensionar, os balões já abertos requebram sozinhos (debounce de 200 ms, sem laço: só reajusta quando a largura muda).
- Citação da resposta acompanha a mesma proporção (60% da largura do balão).

## v1.31 — ajustes da resposta + correção de travamento
- Duplo-clique na mensagem também abre a resposta (atalho ao lado do botão direito).
- Citação no balão com largura/altura ajustadas: trecho limitado a 140 caracteres com "…", quebra em 220 px, nome até 40 caracteres — balão volta a ficar proporcional ao texto.
- Correção: crash `RecursionError` ao centralizar janelas (`center_window`/`center_soon`): `update_idletasks` reexecutava o callback do `<Map>`; agora há trava de reentrada. `log_crash` também ganhou trava contra recursão.

## v1.30 — responder mensagem específica
- Botão direito em qualquer balão da conversa 1-1 → "Responder": prévia "Respondendo a <nome>" + trecho acima do campo de texto, ✕ cancela.
- O balão enviado ganha citação no topo (barra verde, autor e trecho, estilo WhatsApp); quem recebe vê a mesma citação e o histórico mantém ao reabrir.
- Campo novo `reply` opcional em `protocol.make_msg`/`chat.send_message` (retro-compatível: versões antigas ignoram); citação gravada na tabela `replies` do SQLite.
- Fila offline (v1.29) mantém a citação no reenvio. Grupo fora do escopo desta versão.
- Teste `test_reply.py`.

## v1.29 — fila para contato offline
- Enviar para quem está offline não abre mais aviso de falha: a mensagem é gravada no SQLite (tabela `outbox`) e aparece no balão como `HH:MM:SS (pendente)`.
- Um worker tenta entregar a cada 10s e também logo após o envio; ao receber o ACK, `drop_pending()` limpa a fila e o balão troca `(pendente)` pelo tique ✓ (rodapé avisa).
- Falha de TCP também entra na fila: a mensagem não se perde, fica pendente até o contato responder.
- `chat.send_message(..., msg_id=...)` mantém o id da fila de ponta a ponta; `store.messages_with_ids()` marca o histórico pendente ao reabrir a conversa.
- Limite honesto: o remetente precisa estar com o app aberto quando o destinatário voltar. Sem servidor, não há entrega com os dois desligados.
- Teste `test_outbox.py`.

## v1.28 — log de erros
- Falhas internas passam a ser gravadas em `%APPDATA%\LANMessenger\logs\crash.log` com data, hora, contexto e traceback completo (`log_crash()` em `app_gui.py`).
- O diálogo modal "Application Error" do Tk é substituído por aviso curto na barra de status (`App._install_crash_reporter()`); callbacks `after` (centralização, rolagem, filas de UI/tray/arquivos, anúncio de mensagens) ganharam guarda ampla que registra e segue.
- `__main__.py` instala `sys.excepthook` e `threading.excepthook` para capturar exceções fora da UI (rede, arquivos, descoberta).
- Config > Log > "Abrir pasta do log de erros" abre a pasta no Explorer. Nenhum protocolo, socket, banco ou regra de negócio foi alterado.

## v1.27 — links clicáveis
- Links `http://`/`https://`/`www.` nas mensagens aparecem em azul sublinhado e abrem no navegador ao clicar; pontuação final da frase não entra no link. Balões sem link seguem com um único label (visual inalterado).
- `split_url_segments()`/`open_url()`/`clean_url()` em `app_gui.py`; teste `test_links.py`.

## v1.26 — toast e menções
- Notificações do sistema (toast) no Windows 10/11 para mensagens recebidas — clique na notificação traz o app para frente; Win7/8.1 segue com o balão da bandeja. Opção "Notificações do sistema" em Config > Mensagens.
- Menções na conversa em grupo: `@nome` (aceita nome de exibição ou usuário; comparação sem acento/caixa) destaca o balão de quem é mencionado ("— mencionou você") e gera toast "Você foi mencionado" quando a janela do grupo está em segundo plano.
- Link do projeto no Ajuda (seção 9. PROJETO) e na tela Sobre (clicável).
- `toaster.py` novo; `windows-toasts` só entra no build Win10/11 (excluído do build Win7/py3.8).

## v1.25 - limpeza de terceiros
- Remoção de toda menção a marca de terceiros de mensagens ao usuário e de comentários/docstrings; nenhum comportamento, protocolo, visual ou regra de negócio alterado.

## v1.24 — emojis e eu na lista
- Botão 😊 nas conversas (1-1 e grupo); você aparece na lista como "(você)" e a conversa própria funciona como anotações (loopback real, vai para o histórico); chamadas de worker para a UI via fila thread-safe.
