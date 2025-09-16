"""
Módulo de estilos profesionales para la aplicación
Contiene configuraciones de colores, fuentes y estilos personalizados
"""

# Paleta de colores profesional
COLORS = {
    # Colores principales
    'primary': '#2E86AB',      # Azul principal - Confiable y profesional
    'secondary': '#A23B72',    # Rosa/Magenta - Creativo y moderno
    'accent': '#F18F01',       # Naranja - Energético y llamativo
    
    # Colores de estado
    'success': '#28A745',      # Verde - Éxito y confirmación
    'warning': '#FFC107',      # Amarillo - Advertencia
    'danger': '#DC3545',       # Rojo - Error y peligro
    'info': '#17A2B8',         # Azul claro - Información
    
    # Colores neutros
    'light': '#F8F9FA',        # Gris muy claro - Fondo principal
    'dark': '#343A40',         # Gris oscuro - Texto principal
    'white': '#FFFFFF',        # Blanco - Fondo de tarjetas
    'gray': '#6C757D',         # Gris medio - Texto secundario
    'light_gray': '#E9ECEF',   # Gris claro - Bordes y separadores
    'border': '#DEE2E6',       # Borde gris - Líneas de separación
    
    # Colores de hover y estados
    'primary_hover': '#1E5F7A',
    'primary_pressed': '#0F3F52',
    'secondary_hover': '#7A2A52',
    'secondary_pressed': '#5A1F3A',
    'success_hover': '#218838',
    'success_pressed': '#1E7E34',
    'danger_hover': '#C82333',
    'danger_pressed': '#BD2130'
}

# Configuración de fuentes
FONTS = {
    'title': ('Segoe UI', 18, 'bold'),           # Títulos principales
    'subtitle': ('Segoe UI', 12, 'bold'),        # Subtítulos
    'body': ('Segoe UI', 10),                    # Texto normal
    'small': ('Segoe UI', 9),                    # Texto pequeño
    'button': ('Segoe UI', 10, 'bold'),          # Botones
    'code': ('Consolas', 9),                     # Código y logs
    'monospace': ('Courier New', 9)              # Texto monoespaciado
}

# Configuración de espaciado
SPACING = {
    'xs': 2,      # Extra pequeño
    'sm': 5,      # Pequeño
    'md': 10,     # Mediano
    'lg': 15,     # Grande
    'xl': 20,     # Extra grande
    'xxl': 30     # Muy grande
}

# Configuración de bordes
BORDERS = {
    'none': 0,
    'thin': 1,
    'medium': 2,
    'thick': 3
}

# Configuración de radios de borde
RADIUS = {
    'none': 0,
    'small': 3,
    'medium': 5,
    'large': 8,
    'round': 50
}

# Configuración de sombras
SHADOWS = {
    'none': '0 0 0 0',
    'small': '0 1px 3px rgba(0,0,0,0.12)',
    'medium': '0 2px 6px rgba(0,0,0,0.15)',
    'large': '0 4px 12px rgba(0,0,0,0.20)'
}

# Configuración de iconos
ICONS = {
    # Iconos de archivos
    'file': '📄',
    'csv': '📊',
    'folder': '📁',
    'save': '💾',
    'load': '📂',
    
    # Iconos de acciones
    'search': '🔍',
    'edit': '✏️',
    'delete': '🗑️',
    'add': '➕',
    'remove': '➖',
    'refresh': '🔄',
    'settings': '⚙️',
    'info': 'ℹ️',
    'warning': '⚠️',
    'error': '❌',
    'success': '✅',
    'loading': '⏳',
    
    # Iconos de email
    'email': '📧',
    'send': '📤',
    'receive': '📥',
    'inbox': '📨',
    'outbox': '📤',
    'attachment': '📎',
    
    # Iconos de usuario
    'user': '👤',
    'users': '👥',
    'student': '🎓',
    'teacher': '👨‍🏫',
    'admin': '👨‍💼',
    
    # Iconos de datos
    'data': '📊',
    'chart': '📈',
    'table': '📋',
    'list': '📝',
    'database': '🗄️',
    
    # Iconos de estado
    'online': '🟢',
    'offline': '🔴',
    'pending': '🟡',
    'processing': '⏳',
    'completed': '✅',
    'failed': '❌',
    
    # Iconos de navegación
    'home': '🏠',
    'back': '⬅️',
    'forward': '➡️',
    'up': '⬆️',
    'down': '⬇️',
    'menu': '☰',
    'close': '❌',
    'minimize': '➖',
    'maximize': '➕'
}

# Configuración de temas
THEMES = {
    'light': {
        'bg_primary': COLORS['light'],
        'bg_secondary': COLORS['white'],
        'text_primary': COLORS['dark'],
        'text_secondary': COLORS['gray'],
        'border': COLORS['border']
    },
    'dark': {
        'bg_primary': '#1a1a1a',
        'bg_secondary': '#2d2d2d',
        'text_primary': '#ffffff',
        'text_secondary': '#cccccc',
        'border': '#404040'
    }
}

# Configuración de animaciones
ANIMATIONS = {
    'fade_in': 'fade_in',
    'fade_out': 'fade_out',
    'slide_in': 'slide_in',
    'slide_out': 'slide_out',
    'bounce': 'bounce',
    'pulse': 'pulse'
}

# Configuración de validación
VALIDATION = {
    'email_pattern': r'^[^@\s]+@[^@\s]+\.[^@\s]+$',
    'phone_pattern': r'^\+?[\d\s\-\(\)]+$',
    'name_pattern': r'^[a-zA-ZáéíóúÁÉÍÓÚñÑ\s]+$',
    'number_pattern': r'^\d+(\.\d+)?$'
}

# Configuración de archivos
FILE_CONFIG = {
    'csv_extensions': ['.csv'],
    'excel_extensions': ['.xlsx', '.xls'],
    'text_extensions': ['.txt', '.log'],
    'image_extensions': ['.png', '.jpg', '.jpeg', '.gif', '.bmp'],
    'max_file_size': 10 * 1024 * 1024,  # 10MB
    'default_encoding': 'utf-8'
}

# Configuración de email
EMAIL_CONFIG = {
    'default_smtp_ports': [25, 587, 465],
    'default_imap_ports': [143, 993],
    'default_pop3_ports': [110, 995],
    'max_attachment_size': 25 * 1024 * 1024,  # 25MB
    'timeout': 30,  # segundos
    'max_retries': 3
}

# Configuración de la aplicación
APP_CONFIG = {
    'name': 'Gestor de Datos y Correo',
    'version': '2.0.0',
    'author': 'Sistema de Gestión Académica',
    'description': 'Aplicación profesional para gestión de datos CSV y envío de correos',
    'min_width': 1000,
    'min_height': 700,
    'default_width': 1200,
    'default_height': 800
}

def get_color_scheme(theme='light'):
    """Obtiene el esquema de colores para un tema específico"""
    return THEMES.get(theme, THEMES['light'])

def get_icon(icon_name):
    """Obtiene un icono por nombre"""
    return ICONS.get(icon_name, '❓')

def get_font(font_name):
    """Obtiene una fuente por nombre"""
    return FONTS.get(font_name, FONTS['body'])

def get_spacing(size):
    """Obtiene un espaciado por tamaño"""
    return SPACING.get(size, SPACING['md'])

def get_border(width):
    """Obtiene un ancho de borde por nombre"""
    return BORDERS.get(width, BORDERS['thin'])

def get_radius(size):
    """Obtiene un radio de borde por tamaño"""
    return RADIUS.get(size, RADIUS['small'])

def get_shadow(size):
    """Obtiene una sombra por tamaño"""
    return SHADOWS.get(size, SHADOWS['none'])

def validate_email(email):
    """Valida un email usando el patrón configurado"""
    import re
    return bool(re.match(VALIDATION['email_pattern'], email, re.IGNORECASE))

def validate_phone(phone):
    """Valida un teléfono usando el patrón configurado"""
    import re
    return bool(re.match(VALIDATION['phone_pattern'], phone))

def validate_name(name):
    """Valida un nombre usando el patrón configurado"""
    import re
    return bool(re.match(VALIDATION['name_pattern'], name))

def validate_number(number):
    """Valida un número usando el patrón configurado"""
    import re
    return bool(re.match(VALIDATION['number_pattern'], str(number)))

def get_file_icon(filename):
    """Obtiene el icono apropiado para un tipo de archivo"""
    import os
    ext = os.path.splitext(filename)[1].lower()
    
    if ext in FILE_CONFIG['csv_extensions']:
        return ICONS['csv']
    elif ext in FILE_CONFIG['excel_extensions']:
        return ICONS['data']
    elif ext in FILE_CONFIG['text_extensions']:
        return ICONS['file']
    elif ext in FILE_CONFIG['image_extensions']:
        return ICONS['file']
    else:
        return ICONS['file']

def format_file_size(size_bytes):
    """Formatea el tamaño de un archivo en formato legible"""
    if size_bytes == 0:
        return "0 B"
    
    size_names = ["B", "KB", "MB", "GB", "TB"]
    i = 0
    while size_bytes >= 1024 and i < len(size_names) - 1:
        size_bytes /= 1024.0
        i += 1
    
    return f"{size_bytes:.1f} {size_names[i]}"

def get_status_color(status):
    """Obtiene el color apropiado para un estado"""
    status_colors = {
        'success': COLORS['success'],
        'warning': COLORS['warning'],
        'error': COLORS['danger'],
        'info': COLORS['info'],
        'pending': COLORS['warning'],
        'processing': COLORS['info'],
        'completed': COLORS['success'],
        'failed': COLORS['danger']
    }
    
    return status_colors.get(status.lower(), COLORS['gray'])

def get_status_icon(status):
    """Obtiene el icono apropiado para un estado"""
    status_icons = {
        'success': ICONS['success'],
        'warning': ICONS['warning'],
        'error': ICONS['error'],
        'info': ICONS['info'],
        'pending': ICONS['pending'],
        'processing': ICONS['loading'],
        'completed': ICONS['completed'],
        'failed': ICONS['failed']
    }
    
    return status_icons.get(status.lower(), ICONS['info'])
