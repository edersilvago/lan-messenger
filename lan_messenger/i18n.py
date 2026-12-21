"""Traduções da interface do LAN Messenger."""
from __future__ import annotations

from tkinter import TclError


LANGUAGES = ("PortugueseBrazilian", "EnglishUS", "Spanish")
LANGUAGE_LABELS = {
    "PortugueseBrazilian": "Português (Brasil)",
    "EnglishUS": "English (US)",
    "Spanish": "Español",
}

_TRANSLATIONS: dict[str, dict[str, str]] = {
    "EnglishUS": {
        "Configurações": "Settings",
        "Geral": "General",
        "Mensagens": "Messages",
        "Transferência": "Transfers",
        "Log": "Log",
        "Sons": "Sounds",
        "Atalhos": "Shortcuts",
        "Lista do Usuário": "User List",
        "Ausente após inatividade por": "Away after inactivity for",
        "minuto(s)": "minute(s)",
        "Ocultar usuários offline": "Hide offline users",
        "Iniciar com o Windows": "Start with Windows",
        "Tema:": "Theme:",
        "Configurações dos Grupos...": "Group Settings...",
        "Janela de Mensagem": "Message Window",
        "Exibir mensagens recentes": "Show recent messages",
        "Ocultar pílulas de data (balões sempre têm hora)": "Hide date pills (bubbles always show time)",
        "Ao receber mensagem:": "When receiving a message:",
        "Somente piscar na barra de tarefas": "Only flash the taskbar",
        "Mostrar conversa em primeiro plano": "Show conversation in foreground",
        "Manter foco do teclado na conversa": "Keep keyboard focus in conversation",
        "Notificações do sistema (toast no Windows 10/11)": "System notifications (toast on Windows 10/11)",
        "Tamanho da Fonte": "Font Size",
        "Tamanho (px):": "Size (px):",
        "Visualização:": "Preview:",
        "Exemplo de Texto": "Sample Text",
        "Aceitação de Arquivo": "File Acceptance",
        "Iniciar download automaticamente": "Start download automatically",
        "Perguntar antes (primeira vez por remetente)": "Ask first (once per sender)",
        "Localização dos Arquivos de Entrada": "Incoming Files Location",
        "Habilitar log das mensagens": "Enable message log",
        "Arquivos de Log": "Log Files",
        "Um arquivo de log": "One log file",
        "Um arquivo por usuário": "One file per user",
        "Criar subpasta por usuário": "Create subfolder per user",
        "Pasta dos logs (vazio = padrão)": "Log folder (empty = default)",
        "Erros do aplicativo": "Application Errors",
        "Abrir pasta do log de erros": "Open error log folder",
        "Tocar sons": "Play sounds",
        "Lista de Eventos de Som": "Sound Event List",
        "Mensagem recebida": "Message received",
        "Broadcast recebido": "Broadcast received",
        "Usuário está online": "User is online",
        "Arquivo recebido": "File received",
        "Tocar sempre que a mensagem chegar": "Always play when a message arrives",
        "Somente quando a conversa estiver em segundo plano": "Only when conversation is in background",
        "Repetir som a cada": "Repeat sound every",
        "segundos até a conversa ficar ativa": "seconds until conversation is active",
        "Mensagens e Conversas": "Messages and Conversations",
        "Enviar mensagens usando:": "Send messages using:",
        "Janela Principal": "Main Window",
        "Trazer o programa para a área de trabalho:": "Bring program to desktop:",
        "Cancelar": "Cancel",
        "OK": "OK",
        "Fechar": "Close",
        "Enviar": "Send",
        "Pesquisar contato...": "Search contact...",
        "Nenhum contato encontrado.": "No contact found.",
        "● Disponível": "● Available",
        "● Ocupado": "● Busy",
        "● Ausente": "● Away",
        "Convidar": "Invite",
        "Arquivo(s)": "File(s)",
        "Pasta...": "Folder...",
        "Texto da mensagem:": "Message text:",
        "Texto da mensagem (@nome menciona):": "Message text (@name mentions):",
        "Abrir pasta": "Open folder",
        "Buscar:": "Search:",
        "Buscar": "Search",
        "Exportar TXT": "Export TXT",
        "Nada a exportar.": "Nothing to export.",
        "Destinatários:": "Recipients:",
        "Selecionar": "Select",
        "Todos": "All",
        "Nenhum": "None",
        "Aceitar": "Accept",
        "Sempre aceitar": "Always accept",
        "Recusar": "Decline",
        "Detectar IDs": "Detect IDs",
        "Informações adicionais:": "Additional information:",
        "Idioma:": "Language:",
        "Conversa": "Conversation",
        "Mensagem em massa": "Mass Message",
        "Arquivos recebidos": "Received Files",
        "Histórico": "History",
        "Minhas informações": "My Information",
        "Rede": "Network",
        "Configurações": "Settings",
        "Ajuda e Sobre": "Help and About",
        "Visualizador do Histórico": "History Viewer",
    },
    "Spanish": {
        "Configurações": "Configuración",
        "Geral": "General",
        "Mensagens": "Mensajes",
        "Transferência": "Transferencias",
        "Log": "Registro",
        "Sons": "Sonidos",
        "Atalhos": "Atajos",
        "Lista do Usuário": "Lista de usuarios",
        "Ausente após inatividade por": "Ausente tras inactividad de",
        "minuto(s)": "minuto(s)",
        "Ocultar usuários offline": "Ocultar usuarios sin conexión",
        "Iniciar com o Windows": "Iniciar con Windows",
        "Tema:": "Tema:",
        "Configurações dos Grupos...": "Configuración de grupos...",
        "Janela de Mensagem": "Ventana de mensajes",
        "Exibir mensagens recentes": "Mostrar mensajes recientes",
        "Ocultar pílulas de data (balões sempre têm hora)": "Ocultar fechas (los globos siempre muestran la hora)",
        "Ao receber mensagem:": "Al recibir un mensaje:",
        "Somente piscar na barra de tarefas": "Solo parpadear en la barra de tareas",
        "Mostrar conversa em primeiro plano": "Mostrar conversación en primer plano",
        "Manter foco do teclado na conversa": "Mantener el foco del teclado en la conversación",
        "Notificações do sistema (toast no Windows 10/11)": "Notificaciones del sistema (toast en Windows 10/11)",
        "Tamanho da Fonte": "Tamaño de fuente",
        "Tamanho (px):": "Tamaño (px):",
        "Visualização:": "Vista previa:",
        "Exemplo de Texto": "Texto de ejemplo",
        "Aceitação de Arquivo": "Aceptación de archivos",
        "Iniciar download automaticamente": "Iniciar descarga automáticamente",
        "Perguntar antes (primeira vez por remetente)": "Preguntar antes (una vez por remitente)",
        "Localização dos Arquivos de Entrada": "Ubicación de archivos recibidos",
        "Habilitar log das mensagens": "Activar registro de mensajes",
        "Arquivos de Log": "Archivos de registro",
        "Um arquivo de log": "Un archivo de registro",
        "Um arquivo por usuário": "Un archivo por usuario",
        "Criar subpasta por usuário": "Crear subcarpeta por usuario",
        "Pasta dos logs (vazio = padrão)": "Carpeta de registros (vacío = predeterminada)",
        "Erros do aplicativo": "Errores de la aplicación",
        "Abrir pasta do log de erros": "Abrir carpeta de errores",
        "Tocar sons": "Reproducir sonidos",
        "Lista de Eventos de Som": "Lista de eventos de sonido",
        "Mensagem recebida": "Mensaje recibido",
        "Broadcast recebido": "Difusión recibida",
        "Usuário está online": "Usuario conectado",
        "Arquivo recebido": "Archivo recibido",
        "Tocar sempre que a mensagem chegar": "Reproducir siempre al recibir un mensaje",
        "Somente quando a conversa estiver em segundo plano": "Solo cuando la conversación esté en segundo plano",
        "Repetir som a cada": "Repetir sonido cada",
        "segundos até a conversa ficar ativa": "segundos hasta activar la conversación",
        "Mensagens e Conversas": "Mensajes y conversaciones",
        "Enviar mensagens usando:": "Enviar mensajes usando:",
        "Janela Principal": "Ventana principal",
        "Trazer o programa para a área de trabalho:": "Traer el programa al escritorio:",
        "Cancelar": "Cancelar",
        "Fechar": "Cerrar",
        "Enviar": "Enviar",
        "Pesquisar contato...": "Buscar contacto...",
        "Nenhum contato encontrado.": "No se encontraron contactos.",
        "● Disponível": "● Disponible",
        "● Ocupado": "● Ocupado",
        "● Ausente": "● Ausente",
        "Convidar": "Invitar",
        "Arquivo(s)": "Archivo(s)",
        "Pasta...": "Carpeta...",
        "Texto da mensagem:": "Texto del mensaje:",
        "Texto da mensagem (@nome menciona):": "Texto del mensaje (@nombre menciona):",
        "Abrir pasta": "Abrir carpeta",
        "Buscar:": "Buscar:",
        "Buscar": "Buscar",
        "Exportar TXT": "Exportar TXT",
        "Nada a exportar.": "Nada que exportar.",
        "Destinatários:": "Destinatarios:",
        "Selecionar": "Seleccionar",
        "Todos": "Todos",
        "Nenhum": "Ninguno",
        "Aceitar": "Aceptar",
        "Sempre aceitar": "Aceptar siempre",
        "Recusar": "Rechazar",
        "Detectar IDs": "Detectar IDs",
        "Informações adicionais:": "Información adicional:",
        "Idioma:": "Idioma:",
        "Conversa": "Conversación",
        "Mensagem em massa": "Mensaje masivo",
        "Arquivos recebidos": "Archivos recibidos",
        "Histórico": "Historial",
        "Minhas informações": "Mi información",
        "Rede": "Red",
        "Configurações": "Configuración",
        "Ajuda e Sobre": "Ayuda y acerca de",
        "Visualizador do Histórico": "Visor del historial",
    },
}


_current_language = "PortugueseBrazilian"


def normalize_language(language: str) -> str:
    return language if language in LANGUAGES else "PortugueseBrazilian"


def set_language(language: str) -> str:
    global _current_language
    _current_language = normalize_language(language)
    return _current_language


def tr(text: str, language: str | None = None) -> str:
    lang = normalize_language(language or _current_language)
    return _TRANSLATIONS.get(lang, {}).get(text, text)


def localize_widget(widget, language: str | None = None) -> None:
    """Traduz textos exatos de controles já criados, sem tocar em dados do usuário."""
    lang = normalize_language(language or _current_language)
    try:
        text = widget.cget("text")
        if isinstance(text, str) and text:
            original = getattr(widget, "_lan_original_text", text)
            setattr(widget, "_lan_original_text", original)
            widget.configure(text=tr(original, lang))
    except (TclError, ValueError, AttributeError):
        pass
    try:
        placeholder = widget.cget("placeholder_text")
        if isinstance(placeholder, str) and placeholder:
            original = getattr(widget, "_lan_original_placeholder", placeholder)
            setattr(widget, "_lan_original_placeholder", original)
            widget.configure(placeholder_text=tr(original, lang))
    except (TclError, ValueError, AttributeError):
        pass
    try:
        values = widget.cget("values")
        if values:
            original = getattr(widget, "_lan_original_values", tuple(values))
            setattr(widget, "_lan_original_values", original)
            widget.configure(values=[tr(str(value), lang) for value in original])
    except (TclError, ValueError, AttributeError):
        pass
    try:
        for child in widget.winfo_children():
            localize_widget(child, lang)
    except (TclError, AttributeError):
        pass
