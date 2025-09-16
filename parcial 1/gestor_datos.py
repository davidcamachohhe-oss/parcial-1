"""
Aplicación principal del Gestor de Datos y Correo
Interfaz gráfica profesional con tkinter en pestañas
Cumple requisitos funcionales: Registro, Visualización, Envío y Recepción
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import os
import threading
from typing import List, Optional
import csv_helpers
import email_helpers
import config
import estilos

# Importar configuración de estilos
COLORS = estilos.COLORS
FONTS = estilos.FONTS
ICONS = estilos.ICONS

COLUMNS_BASE = ["Nombre", "Edad", "Nota1", "Nota2", "Nota3"]
COLUMNS_EXTRA = ["Genero", "Actividades"]
COLUMNS_FULL = COLUMNS_BASE + COLUMNS_EXTRA

class GestorDatosApp:
    """Aplicación principal del Gestor de Datos y Correo"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("📊 Gestor de Datos y Correo - Python")
        self.root.geometry("1200x800")
        self.root.resizable(True, True)
        self.root.configure(bg=COLORS['light'])
        
        # Configurar estilo de ttk
        self.configurar_estilos()
        
        # Variables de datos
        self.datos_estudiantes: List[List[str]] = []
        self.archivo_actual: Optional[str] = None
        self.tree_iid_to_index = {}
        
        # Variables de formulario de registro
        self.var_reg_nombre = tk.StringVar()
        self.var_reg_edad = tk.StringVar()
        self.var_reg_nota1 = tk.StringVar()
        self.var_reg_nota2 = tk.StringVar()
        self.var_reg_nota3 = tk.StringVar()
        self.var_reg_genero = tk.StringVar(value="Masculino")
        self.var_reg_act_deportes = tk.BooleanVar(value=False)
        self.var_reg_act_musica = tk.BooleanVar(value=False)
        self.var_reg_act_arte = tk.BooleanVar(value=False)
        
        # Configurar la interfaz por pestañas
        self.configurar_interfaz()
        self.cargar_dominios_permitidos()
        
        # Log inicial
        self.log_mensaje("Aplicación iniciada correctamente.", "success")
    
    def configurar_estilos(self):
        """Configura los estilos profesionales de ttk"""
        style = ttk.Style()
        
        # Configurar tema
        style.theme_use('clam')
        
        # Estilo para botones principales
        style.configure('Primary.TButton',
                       background=COLORS['primary'],
                       foreground=COLORS['white'],
                       font=FONTS['button'],
                       padding=(10, 8),
                       relief='flat',
                       borderwidth=0)
        
        style.map('Primary.TButton',
                 background=[('active', '#1E5F7A'),
                           ('pressed', '#0F3F52')])
        
        # Estilo para botones secundarios
        style.configure('Secondary.TButton',
                       background=COLORS['secondary'],
                       foreground=COLORS['white'],
                       font=FONTS['button'],
                       padding=(10, 8),
                       relief='flat',
                       borderwidth=0)
        
        style.map('Secondary.TButton',
                 background=[('active', '#7A2A52'),
                           ('pressed', '#5A1F3A')])
        
        # Estilo para botones de éxito
        style.configure('Success.TButton',
                       background=COLORS['success'],
                       foreground=COLORS['white'],
                       font=FONTS['button'],
                       padding=(10, 8),
                       relief='flat',
                       borderwidth=0)
        
        style.map('Success.TButton',
                 background=[('active', '#D17A01'),
                           ('pressed', '#B86501')])
        
        # Estilo para botones de peligro
        style.configure('Danger.TButton',
                       background=COLORS['danger'],
                       foreground=COLORS['white'],
                       font=FONTS['button'],
                       padding=(10, 8),
                       relief='flat',
                       borderwidth=0)
        
        style.map('Danger.TButton',
                 background=[('active', '#A32E15'),
                           ('pressed', '#7F2411')])
        
        # Estilo para botones pequeños
        style.configure('Small.TButton',
                       background=COLORS['gray'],
                       foreground=COLORS['white'],
                       font=FONTS['small'],
                       padding=(6, 4),
                       relief='flat',
                       borderwidth=0)
        
        # Estilo para labels
        style.configure('Title.TLabel',
                       background=COLORS['light'],
                       foreground=COLORS['dark'],
                       font=FONTS['title'])
        
        style.configure('Subtitle.TLabel',
                       background=COLORS['light'],
                       foreground=COLORS['primary'],
                       font=FONTS['subtitle'])
        
        style.configure('Body.TLabel',
                       background=COLORS['light'],
                       foreground=COLORS['dark'],
                       font=FONTS['body'])
        
        # Estilo para frames
        style.configure('Card.TFrame',
                       background=COLORS['white'],
                       relief='solid',
                       borderwidth=1)
        
        style.configure('Header.TFrame',
                       background=COLORS['primary'],
                       relief='flat')
        
        # Estilo para treeview
        style.configure('Professional.Treeview',
                       background=COLORS['white'],
                       foreground=COLORS['dark'],
                       fieldbackground=COLORS['white'],
                       font=FONTS['body'],
                       rowheight=25)
        
        style.configure('Professional.Treeview.Heading',
                       background=COLORS['primary'],
                       foreground=COLORS['white'],
                       font=FONTS['button'],
                       relief='flat')
        
        style.map('Professional.Treeview',
                 background=[('selected', COLORS['info'])])
        
        # Estilo para entry
        style.configure('Professional.TEntry',
                       fieldbackground=COLORS['white'],
                       foreground=COLORS['dark'],
                       font=FONTS['body'],
                       relief='solid',
                       borderwidth=1)
        
        # Estilo para labelframe
        style.configure('Card.TLabelframe',
                       background=COLORS['white'],
                       foreground=COLORS['primary'],
                       font=FONTS['subtitle'],
                       relief='solid',
                       borderwidth=1)
        
        style.configure('Card.TLabelframe.Label',
                       background=COLORS['white'],
                       foreground=COLORS['primary'],
                       font=FONTS['subtitle'])
    
    def configurar_interfaz(self):
        """Configura todos los elementos de la interfaz profesional en pestañas"""
        # Grid principal
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=0)
        self.root.rowconfigure(1, weight=1)
        self.root.rowconfigure(2, weight=1)
        self.root.rowconfigure(3, weight=0)
        
        # Header
        self.crear_header()
        
        # Notebook con pestañas
        self.notebook = ttk.Notebook(self.root)
        self.notebook.grid(row=1, column=0, sticky=(tk.N, tk.S, tk.E, tk.W), padx=15)
        
        # Tabs
        self.tab_registro = ttk.Frame(self.notebook)
        self.tab_visualizacion = ttk.Frame(self.notebook)
        self.tab_envio = ttk.Frame(self.notebook)
        self.tab_recepcion = ttk.Frame(self.notebook)
        
        self.notebook.add(self.tab_registro, text="📝 Registro")
        self.notebook.add(self.tab_visualizacion, text="📊 Visualización")
        self.notebook.add(self.tab_envio, text="📧 Envío de Correos")
        self.notebook.add(self.tab_recepcion, text="📥 Recepción")
        
        # Construir contenido de Tabs
        self.crear_tab_registro(self.tab_registro)
        self.crear_tab_visualizacion(self.tab_visualizacion)
        self.crear_tab_envio(self.tab_envio)
        self.crear_tab_recepcion(self.tab_recepcion)
        
        # Panel inferior - Log
        self.crear_panel_log()
    
    def crear_header(self):
        """Crea el header principal de la aplicación"""
        header_frame = ttk.Frame(self.root, style='Header.TFrame')
        header_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 5))
        header_frame.columnconfigure(0, weight=1)
        
        # Título principal
        titulo_frame = ttk.Frame(header_frame, style='Header.TFrame')
        titulo_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=20, pady=15)
        
        titulo = ttk.Label(titulo_frame, text="📊 Gestor de Datos y Correo", 
                          style='Title.TLabel')
        titulo.pack(side=tk.LEFT)
        
        # Subtítulo
        subtitulo = ttk.Label(titulo_frame, text="Sistema de Gestión Académica", 
                             style='Body.TLabel')
        subtitulo.pack(side=tk.LEFT, padx=(10, 0))
        
        # Información de estado
        self.label_estado = ttk.Label(titulo_frame, text="● Listo", 
                                     style='Body.TLabel')
        self.label_estado.pack(side=tk.RIGHT)
    
    # ============ TAB REGISTRO ============
    def crear_tab_registro(self, parent):
        """Crea el formulario de registro con validaciones"""
        parent.columnconfigure(0, weight=1)
        
        frm = ttk.LabelFrame(parent, text="📝 Registro de Estudiantes", style='Card.TLabelframe', padding=20)
        frm.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=5, pady=10)
        for i in range(4):
            frm.columnconfigure(i, weight=1)
        
        # Campos básicos
        ttk.Label(frm, text="Nombre:", style='Body.TLabel').grid(row=0, column=0, sticky=tk.W, pady=5)
        ttk.Entry(frm, textvariable=self.var_reg_nombre, style='Professional.TEntry').grid(row=0, column=1, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Label(frm, text="Edad:", style='Body.TLabel').grid(row=0, column=2, sticky=tk.W, pady=5)
        ttk.Entry(frm, textvariable=self.var_reg_edad, style='Professional.TEntry').grid(row=0, column=3, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Label(frm, text="Nota 1:", style='Body.TLabel').grid(row=1, column=0, sticky=tk.W, pady=5)
        ttk.Entry(frm, textvariable=self.var_reg_nota1, style='Professional.TEntry').grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Label(frm, text="Nota 2:", style='Body.TLabel').grid(row=1, column=2, sticky=tk.W, pady=5)
        ttk.Entry(frm, textvariable=self.var_reg_nota2, style='Professional.TEntry').grid(row=1, column=3, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Label(frm, text="Nota 3:", style='Body.TLabel').grid(row=2, column=0, sticky=tk.W, pady=5)
        ttk.Entry(frm, textvariable=self.var_reg_nota3, style='Professional.TEntry').grid(row=2, column=1, sticky=(tk.W, tk.E), pady=5)
        
        # Género
        genero_frame = ttk.LabelFrame(frm, text="Género", style='Card.TLabelframe', padding=10)
        genero_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))
        ttk.Radiobutton(genero_frame, text="Masculino", variable=self.var_reg_genero, value="Masculino").pack(side=tk.LEFT, padx=10)
        ttk.Radiobutton(genero_frame, text="Femenino", variable=self.var_reg_genero, value="Femenino").pack(side=tk.LEFT, padx=10)
        
        # Actividades
        act_frame = ttk.LabelFrame(frm, text="Actividades extracurriculares", style='Card.TLabelframe', padding=10)
        act_frame.grid(row=3, column=2, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))
        ttk.Checkbutton(act_frame, text="Deportes", variable=self.var_reg_act_deportes).pack(side=tk.LEFT, padx=10)
        ttk.Checkbutton(act_frame, text="Música", variable=self.var_reg_act_musica).pack(side=tk.LEFT, padx=10)
        ttk.Checkbutton(act_frame, text="Arte", variable=self.var_reg_act_arte).pack(side=tk.LEFT, padx=10)
        
        # Botones
        btn_frame = ttk.Frame(frm)
        btn_frame.grid(row=4, column=0, columnspan=4, pady=15)
        ttk.Button(btn_frame, text="Registrar", style='Success.TButton', command=self.registrar_estudiante).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Limpiar", style='Small.TButton', command=self.limpiar_form_registro).pack(side=tk.LEFT, padx=5)
    
    def validar_registro(self) -> bool:
        """Valida los datos del formulario de registro"""
        nombre = self.var_reg_nombre.get().strip()
        edad = self.var_reg_edad.get().strip()
        n1 = self.var_reg_nota1.get().strip()
        n2 = self.var_reg_nota2.get().strip()
        n3 = self.var_reg_nota3.get().strip()
        
        if not nombre or not estilos.validate_name(nombre):
            messagebox.showwarning("Validación", "Ingrese un nombre válido (solo letras y espacios).")
            return False
        
        if not edad.isdigit() or int(edad) <= 0:
            messagebox.showwarning("Validación", "Edad inválida. Ingrese un número entero positivo.")
            return False
        
        for idx, valor in enumerate([n1, n2, n3], start=1):
            try:
                v = float(valor)
                if v < 0 or v > 5:
                    messagebox.showwarning("Validación", f"Nota {idx} fuera de rango (0 a 5).")
                    return False
            except ValueError:
                messagebox.showwarning("Validación", f"Nota {idx} inválida.")
                return False
        
        return True
    
    def limpiar_form_registro(self):
        self.var_reg_nombre.set("")
        self.var_reg_edad.set("")
        self.var_reg_nota1.set("")
        self.var_reg_nota2.set("")
        self.var_reg_nota3.set("")
        self.var_reg_genero.set("Masculino")
        self.var_reg_act_deportes.set(False)
        self.var_reg_act_musica.set(False)
        self.var_reg_act_arte.set(False)
    
    def registrar_estudiante(self):
        """Registra un estudiante en el arreglo y actualiza la interfaz"""
        if not self.validar_registro():
            return
        
        self.asegurar_cabecera()
        nombre = self.var_reg_nombre.get().strip()
        edad = self.var_reg_edad.get().strip()
        n1 = self.var_reg_nota1.get().strip()
        n2 = self.var_reg_nota2.get().strip()
        n3 = self.var_reg_nota3.get().strip()
        genero = self.var_reg_genero.get()
        actividades = ", ".join([
            act for act, flag in [
                ("Deportes", self.var_reg_act_deportes.get()),
                ("Música", self.var_reg_act_musica.get()),
                ("Arte", self.var_reg_act_arte.get())
            ] if flag
        ])
        
        nueva_fila = [nombre, edad, n1, n2, n3, genero, actividades]
        self.datos_estudiantes.append(nueva_fila)
        
        self.mostrar_datos_en_tree()
        self.actualizar_listbox_nombres()
        self.log_mensaje(f"Estudiante '{nombre}' registrado exitosamente.", "success")
        self.limpiar_form_registro()
        self.notebook.select(self.tab_visualizacion)
    
    # ============ TAB VISUALIZACIÓN ============
    def crear_tab_visualizacion(self, parent):
        parent.columnconfigure(0, weight=3)
        parent.columnconfigure(1, weight=2)
        parent.rowconfigure(1, weight=1)
        
        # Barra de herramientas
        self.crear_barra_herramientas(parent)
        
        # Tabla de datos
        self.crear_tabla_datos(parent)
        
        # Panel derecho - Detalles y ListBox nombres
        self.crear_panel_derecho_visualizacion(parent)
    
    def crear_barra_herramientas(self, parent):
        """Crea la barra de herramientas con botones estilizados"""
        toolbar_frame = ttk.Frame(parent)
        toolbar_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Botones principales
        btn_cargar = ttk.Button(toolbar_frame, text=f"{ICONS['load']} Cargar CSV", 
                               style='Primary.TButton', command=self.cargar_csv)
        btn_cargar.pack(side=tk.LEFT, padx=(0, 8))
        
        btn_guardar = ttk.Button(toolbar_frame, text=f"{ICONS['save']} Guardar CSV", 
                                style='Success.TButton', command=self.guardar_csv)
        btn_guardar.pack(side=tk.LEFT, padx=(0, 8))
        
        # Separador visual
        separator = ttk.Separator(toolbar_frame, orient='vertical')
        separator.pack(side=tk.LEFT, fill='y', padx=10)
        
        # Búsqueda
        ttk.Label(toolbar_frame, text=f"{ICONS['search']} Buscar:", style='Body.TLabel').pack(side=tk.LEFT, padx=(0, 5))
        
        self.var_buscar = tk.StringVar()
        entry_buscar = ttk.Entry(toolbar_frame, textvariable=self.var_buscar, 
                                style='Professional.TEntry', width=20)
        entry_buscar.pack(side=tk.LEFT, padx=(0, 8))
        entry_buscar.bind('<Return>', lambda e: self.buscar_estudiante())
        
        btn_buscar = ttk.Button(toolbar_frame, text=ICONS['search'], 
                               style='Small.TButton', command=self.buscar_estudiante)
        btn_buscar.pack(side=tk.LEFT)

        # Acceso rápido a Enviar Correo
        separator2 = ttk.Separator(toolbar_frame, orient='vertical')
        separator2.pack(side=tk.LEFT, fill='y', padx=10)

        btn_enviar_toolbar = ttk.Button(toolbar_frame, text=f"{ICONS['send']} Enviar Correo", 
                                        style='Primary.TButton', command=self.enviar_correo)
        btn_enviar_toolbar.pack(side=tk.LEFT, padx=(8, 0))
    
    def crear_tabla_datos(self, parent):
        """Crea la tabla de datos con estilo profesional"""
        # Frame para la tabla
        table_frame = ttk.Frame(parent)
        table_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 10))
        table_frame.columnconfigure(0, weight=1)
        table_frame.rowconfigure(0, weight=1)
        
        # Treeview con estilo profesional
        self.tree = ttk.Treeview(table_frame, columns=tuple(COLUMNS_BASE), 
                                show="headings", style='Professional.Treeview', height=10)
        
        # Configurar columnas con anchos apropiados
        columnas = {
            "Nombre": 180,
            "Edad": 60,
            "Nota1": 80,
            "Nota2": 80,
            "Nota3": 80
        }
        
        for col, width in columnas.items():
            self.tree.heading(col, text=col, anchor='center')
            self.tree.column(col, width=width, anchor='center')
        
        # Scrollbars
        v_scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.tree.yview)
        h_scrollbar = ttk.Scrollbar(table_frame, orient=tk.HORIZONTAL, command=self.tree.xview)
        
        self.tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        # Grid de la tabla
        self.tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        v_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        h_scrollbar.grid(row=1, column=0, sticky=(tk.W, tk.E))
        
        # Bind eventos
        self.tree.bind('<<TreeviewSelect>>', self.on_select_estudiante)
        self.tree.bind('<Double-1>', self.on_double_click_estudiante)
    
    def crear_panel_derecho_visualizacion(self, parent):
        right = ttk.Frame(parent)
        right.grid(row=1, column=1, sticky=(tk.N, tk.S, tk.E, tk.W))
        right.columnconfigure(0, weight=1)
        
        # ListBox de nombres
        lb_frame = ttk.LabelFrame(right, text="🧾 Lista de Estudiantes", style='Card.TLabelframe', padding=10)
        lb_frame.grid(row=0, column=0, sticky=(tk.W, tk.E))
        lb_frame.columnconfigure(0, weight=1)
        
        self.listbox_nombres = tk.Listbox(lb_frame, height=5, font=FONTS['body'],
                                          bg=COLORS['white'], fg=COLORS['dark'],
                                          selectbackground=COLORS['info'],
                                          relief='solid', borderwidth=1)
        self.listbox_nombres.grid(row=0, column=0, sticky=(tk.W, tk.E))
        self.listbox_nombres.bind('<<ListboxSelect>>', self.on_select_listbox_nombre)
        
        sb_nombres = ttk.Scrollbar(lb_frame, orient=tk.VERTICAL, command=self.listbox_nombres.yview)
        self.listbox_nombres.configure(yscrollcommand=sb_nombres.set)
        sb_nombres.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Detalles del estudiante
        frame_detalles = ttk.LabelFrame(right, text="👤 Detalles del Estudiante", 
                                       style='Card.TLabelframe', padding=15)
        frame_detalles.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N), pady=(10, 0))
        frame_detalles.columnconfigure(1, weight=1)
        
        campos = [
            ("👤", "Nombre:", "var_nombre"),
            ("🎂", "Edad:", "var_edad"),
            ("📊", "Promedio:", "var_promedio"),
            ("🎯", "Estado:", "var_estado"),
            ("⚧", "Género:", "var_genero"),
            ("🎭", "Actividades:", "var_actividades")
        ]
        
        self.var_nombre = tk.StringVar()
        self.var_edad = tk.StringVar()
        self.var_promedio = tk.StringVar()
        self.var_estado = tk.StringVar()
        self.var_genero = tk.StringVar()
        self.var_actividades = tk.StringVar()
        
        for i, (icono, label, var_name) in enumerate(campos):
            icon_label = ttk.Label(frame_detalles, text=icono, style='Body.TLabel')
            icon_label.grid(row=i, column=0, sticky=tk.W, pady=3, padx=(0, 5))
            text_label = ttk.Label(frame_detalles, text=label, style='Body.TLabel')
            text_label.grid(row=i, column=1, sticky=tk.W, pady=3)
            entry = ttk.Entry(frame_detalles, textvariable=getattr(self, var_name), state="readonly", 
                             style='Professional.TEntry')
            entry.grid(row=i, column=2, sticky=(tk.W, tk.E), pady=3, padx=(10, 0))
        
        # Indicador visual Aprobado/Reprobado (simil PictureBox)
        indicador_frame = ttk.LabelFrame(right, text="📷 Indicador", style='Card.TLabelframe', padding=10)
        indicador_frame.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=(10, 0))
        
        self.lbl_indicador = ttk.Label(indicador_frame, text="", style='Subtitle.TLabel')
        self.lbl_indicador.pack(pady=5)
    
    def actualizar_indicador_estado(self, promedio: float):
        if promedio >= 3.0:
            self.lbl_indicador.config(text="✅ APROBADO", foreground=COLORS['success'])
        else:
            self.lbl_indicador.config(text="❌ REPROBADO", foreground=COLORS['danger'])
    
    # ============ TAB ENVÍO ============
    def crear_tab_envio(self, parent):
        parent.columnconfigure(0, weight=1)
        
        # Configuración de email + dominios
        frame_email = ttk.LabelFrame(parent, text="📧 Envío de Correos", 
                                     style='Card.TLabelframe', padding=15)
        frame_email.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 15))
        frame_email.columnconfigure(1, weight=1)
        
        # Email destino
        ttk.Label(frame_email, text="📮 Email Destino:", style='Body.TLabel').grid(row=0, column=0, sticky=tk.W, pady=3)
        self.var_email_destino = tk.StringVar(value="ejemplo@universidad.edu.co")
        ttk.Entry(frame_email, textvariable=self.var_email_destino, 
                 style='Professional.TEntry').grid(row=0, column=1, sticky=(tk.W, tk.E), pady=3, padx=(10, 0))
        
        # Asunto
        ttk.Label(frame_email, text="📝 Asunto:", style='Body.TLabel').grid(row=1, column=0, sticky=tk.W, pady=3)
        self.var_asunto = tk.StringVar(value="Información del Estudiante")
        ttk.Entry(frame_email, textvariable=self.var_asunto, 
                 style='Professional.TEntry').grid(row=1, column=1, sticky=(tk.W, tk.E), pady=3, padx=(10, 0))
        
        # Cuerpo del mensaje
        ttk.Label(frame_email, text="📄 Cuerpo:", style='Body.TLabel').grid(row=2, column=0, sticky=(tk.W, tk.N), pady=3)
        self.text_cuerpo = scrolledtext.ScrolledText(frame_email, height=4, width=30, 
                                                    font=FONTS['body'], wrap=tk.WORD)
        self.text_cuerpo.grid(row=2, column=1, sticky=(tk.W, tk.E), pady=3, padx=(10, 0))
        self.text_cuerpo.insert(tk.END, "Estimado/a,\n\nAdjunto encontrará la información del estudiante seleccionado.\n\nSaludos cordiales.")
        
        # Dominios permitidos
        frame_dominios = ttk.LabelFrame(parent, text="🌐 Dominios Permitidos", 
                                       style='Card.TLabelframe', padding=15)
        frame_dominios.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        frame_dominios.columnconfigure(0, weight=1)
        frame_dominios.rowconfigure(0, weight=1)
        
        listbox_frame = ttk.Frame(frame_dominios)
        listbox_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        listbox_frame.columnconfigure(0, weight=1)
        listbox_frame.rowconfigure(0, weight=1)
        
        self.listbox_dominios = tk.Listbox(listbox_frame, height=4, font=FONTS['body'],
                                          bg=COLORS['white'], fg=COLORS['dark'],
                                          selectbackground=COLORS['info'],
                                          relief='solid', borderwidth=1)
        self.listbox_dominios.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        scrollbar_dominios = ttk.Scrollbar(listbox_frame, orient=tk.VERTICAL, 
                                          command=self.listbox_dominios.yview)
        self.listbox_dominios.configure(yscrollcommand=scrollbar_dominios.set)
        scrollbar_dominios.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Botones de envío y configuración
        frame_botones_email = ttk.Frame(parent)
        frame_botones_email.grid(row=2, column=0, pady=(15, 0))
        
        btn_enviar = ttk.Button(frame_botones_email, text="📤 Enviar Correo", 
                               style='Primary.TButton', command=self.enviar_correo)
        btn_enviar.pack(side=tk.LEFT, padx=(0, 8))
        
        btn_config = ttk.Button(frame_botones_email, text="⚙️ Configurar", 
                               style='Small.TButton', command=self.configurar_email)
        btn_config.pack(side=tk.LEFT)
    
    # ============ TAB RECEPCIÓN ============
    def crear_tab_recepcion(self, parent):
        parent.columnconfigure(0, weight=1)
        parent.rowconfigure(1, weight=1)
        
        # Info de configuración
        info = ttk.Label(parent, text="Leer los últimos 5 correos usando IMAP según config.ini o variables de entorno.", style='Body.TLabel')
        info.grid(row=0, column=0, sticky=tk.W, padx=5, pady=(10, 5))
        
        # Área de resultados
        self.text_recepcion = scrolledtext.ScrolledText(parent, height=12, font=FONTS['code'], wrap=tk.WORD,
                                                        bg=COLORS['light_gray'], fg=COLORS['dark'])
        self.text_recepcion.grid(row=1, column=0, sticky=(tk.N, tk.S, tk.E, tk.W), padx=5)
        
        # Botones
        btn_frame = ttk.Frame(parent)
        btn_frame.grid(row=2, column=0, pady=10)
        ttk.Button(btn_frame, text="📥 Leer Correos", style='Secondary.TButton', command=self.leer_correos_tab).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="🗑️ Limpiar", style='Danger.TButton', command=lambda: self.text_recepcion.delete(1.0, tk.END)).pack(side=tk.LEFT, padx=5)
    
    def leer_correos_tab(self):
        def leer_en_hilo():
            try:
                if not email_helpers.EmailHelpers.validar_configuracion_smtp():
                    self.root.after(0, lambda: messagebox.showwarning(
                        "Configuración incompleta", 
                        "La configuración de email no está completa.\nConfigure las credenciales en config.ini o variables de entorno."
                    ))
                    return
                correos = email_helpers.EmailReceiver.leer_correos_configuracion(5)
                
                if not correos:
                    self.root.after(0, lambda: messagebox.showinfo("Sin correos", "No se encontraron correos en la bandeja de entrada."))
                    return
                
                info = f"Se leyeron {len(correos)} correos:\n\n"
                for i, correo in enumerate(correos, 1):
                    info += f"{i}. Asunto: {correo['asunto']}\n"
                    info += f"   De: {correo['remitente']}\n"
                    info += f"   Fecha: {correo['fecha']}\n"
                    info += f"   Adjuntos: {'Sí' if correo['tiene_adjuntos'] else 'No'}\n"
                    info += f"   Vista previa: {correo['vista_previa']}\n\n"
                
                def actualizar():
                    self.text_recepcion.delete(1.0, tk.END)
                    self.text_recepcion.insert(tk.END, info)
                    self.log_mensaje(f"Se leyeron {len(correos)} correos")
                self.root.after(0, actualizar)
            except Exception as e:
                self.root.after(0, lambda: messagebox.showerror("Error", f"Error al leer correos: {str(e)}"))
                self.root.after(0, lambda: self.log_mensaje(f"Error al leer correos: {str(e)}"))
        threading.Thread(target=leer_en_hilo, daemon=True).start()
    
    # ============ LOG ============
    def crear_panel_log(self):
        """Crea el panel de log de actividades"""
        frame_log = ttk.LabelFrame(self.root, text="📋 Log de Actividades", 
                                  style='Card.TLabelframe', padding=15)
        frame_log.grid(row=3, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=15, pady=(10, 15))
        frame_log.columnconfigure(0, weight=1)
        frame_log.rowconfigure(0, weight=1)
        
        log_frame = ttk.Frame(frame_log)
        log_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
        
        self.text_log = scrolledtext.ScrolledText(log_frame, height=4, state=tk.DISABLED,
                                                 font=FONTS['small'], wrap=tk.WORD,
                                                 bg=COLORS['light_gray'], fg=COLORS['dark'])
        self.text_log.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        btn_limpiar = ttk.Button(log_frame, text="🗑️ Limpiar Log", 
                                style='Danger.TButton', command=self.limpiar_log)
        btn_limpiar.grid(row=1, column=0, pady=(10, 0))
    
    # ============ UTILIDADES Y EVENTOS ============
    def on_double_click_estudiante(self, event):
        """Doble clic: eliminación de estudiante con confirmación"""
        selection = self.tree.selection()
        if not selection:
            return
        iid = selection[0]
        if iid not in self.tree_iid_to_index:
            return
        idx = self.tree_iid_to_index[iid]  # índice en self.datos_estudiantes (real)
        fila = self.datos_estudiantes[idx]
        nombre = fila[0]
        if messagebox.askyesno("Eliminar", f"¿Desea eliminar al estudiante '{nombre}'?"):
            del self.datos_estudiantes[idx]
            self.mostrar_datos_en_tree()
            self.actualizar_listbox_nombres()
            self.log_mensaje(f"Estudiante '{nombre}' eliminado.", "warning")
    
    def asegurar_cabecera(self):
        """Garantiza que la estructura incluya cabecera completa y rellena filas cortas"""
        if not self.datos_estudiantes:
            self.datos_estudiantes = [COLUMNS_FULL[:]]
            return
        # Si la primera fila no parece cabecera o le faltan columnas, ajustar
        header = self.datos_estudiantes[0]
        if not header or header[0].lower() != "nombre":
            self.datos_estudiantes.insert(0, COLUMNS_FULL[:])
            header = self.datos_estudiantes[0]
        # Expandir cabecera si faltan columnas
        if len(header) < len(COLUMNS_FULL):
            faltantes = COLUMNS_FULL[len(header):]
            self.datos_estudiantes[0] = header + faltantes
        # Rellenar filas con columnas faltantes
        for i in range(1, len(self.datos_estudiantes)):
            if len(self.datos_estudiantes[i]) < len(COLUMNS_FULL):
                self.datos_estudiantes[i] = self.datos_estudiantes[i] + [""] * (len(COLUMNS_FULL) - len(self.datos_estudiantes[i]))
    
    def cargar_dominios_permitidos(self):
        """Carga la lista de dominios permitidos"""
        dominios = [
            "universidad.edu.co",
            "empresa.com",
            "gmail.com",
            "hotmail.com",
            "outlook.com"
        ]
        if hasattr(self, 'listbox_dominios'):
            self.listbox_dominios.delete(0, tk.END)
            for dominio in dominios:
                self.listbox_dominios.insert(tk.END, dominio)
    
    def log_mensaje(self, mensaje: str, tipo: str = "info"):
        """Agrega un mensaje al log con colores según el tipo"""
        import datetime
        timestamp = datetime.datetime.now().strftime("%H:%M:%S")
        
        icono = estilos.get_status_icon(tipo)
        log_text = f"[{timestamp}] {icono} {mensaje}\n"
        
        self.text_log.config(state=tk.NORMAL)
        self.text_log.insert(tk.END, log_text)
        self.text_log.see(tk.END)
        self.text_log.config(state=tk.DISABLED)
        
        self.actualizar_estado(mensaje, tipo)
    
    def actualizar_estado(self, mensaje: str, tipo: str = "info"):
        estados = {
            "info": "● Listo",
            "success": "● Completado",
            "warning": "● Advertencia",
            "error": "● Error",
            "loading": "● Procesando..."
        }
        estado = estados.get(tipo, "● Listo")
        self.label_estado.config(text=estado)
    
    def limpiar_log(self):
        self.text_log.config(state=tk.NORMAL)
        self.text_log.delete(1.0, tk.END)
        self.text_log.config(state=tk.DISABLED)
        self.log_mensaje("Log limpiado.", "success")
    
    def cargar_csv(self):
        """Carga un archivo CSV"""
        try:
            self.log_mensaje("Iniciando carga de archivo CSV...", "loading")
            archivo = filedialog.askopenfilename(
                title="📁 Seleccionar archivo CSV",
                filetypes=[("Archivos CSV", "*.csv"), ("Todos los archivos", "*.*")]
            )
            if archivo:
                self.datos_estudiantes = csv_helpers.CSVHelpers.leer_csv(archivo)
                self.archivo_actual = archivo
                # Asegurar estructura completa
                self.asegurar_cabecera()
                self.mostrar_datos_en_tree()
                self.actualizar_listbox_nombres()
                self.log_mensaje(f"Datos cargados desde: {os.path.basename(archivo)}", "success")
                self.log_mensaje(f"Total de estudiantes: {max(0, len(self.datos_estudiantes) - 1)}", "info")
        except Exception as e:
            messagebox.showerror("❌ Error", f"Error al cargar el archivo: {str(e)}")
            self.log_mensaje(f"Error al cargar archivo: {str(e)}", "error")
    
    def mostrar_datos_en_tree(self):
        """Muestra los datos en el Treeview"""
        # Limpiar treeview
        for item in self.tree.get_children():
            self.tree.delete(item)
        self.tree_iid_to_index.clear()
        
        if not self.datos_estudiantes or len(self.datos_estudiantes) <= 1:
            return
        
        # Agregar datos (saltando la cabecera)
        for i, fila in enumerate(self.datos_estudiantes[1:], 1):
            if len(fila) >= 5:
                iid = self.tree.insert("", tk.END, values=fila[:5])
                # Mapear iid a índice real en datos (incluye cabecera -> índice i)
                self.tree_iid_to_index[iid] = i
    
    def actualizar_listbox_nombres(self):
        if not hasattr(self, 'listbox_nombres'):
            return
        self.listbox_nombres.delete(0, tk.END)
        if not self.datos_estudiantes:
            return
        for fila in self.datos_estudiantes[1:]:
            if fila and len(fila) > 0:
                self.listbox_nombres.insert(tk.END, fila[0])
    
    def on_select_listbox_nombre(self, event):
        sel = self.listbox_nombres.curselection()
        if not sel:
            return
        idx = sel[0]  # índice en la lista sin cabecera
        # Seleccionar la fila correspondiente en el treeview
        items = self.tree.get_children()
        if 0 <= idx < len(items):
            self.tree.selection_set(items[idx])
            self.tree.see(items[idx])
            self.on_select_estudiante(None)
    
    def on_select_estudiante(self, event):
        """Maneja la selección de un estudiante en el treeview"""
        selection = self.tree.selection()
        if not selection:
            return
        iid = selection[0]
        if iid not in self.tree_iid_to_index:
            return
        idx = self.tree_iid_to_index[iid]
        fila = self.datos_estudiantes[idx]
        
        if len(fila) >= 5:
            self.var_nombre.set(fila[0])
            self.var_edad.set(fila[1])
            notas = [fila[2], fila[3], fila[4]]
            promedio = csv_helpers.ArrayHelpers.calcular_promedio(notas)
            self.var_promedio.set(f"{promedio:.2f}")
            estado = "APROBADO" if csv_helpers.ArrayHelpers.esta_aprobado(promedio) else "REPROBADO"
            self.var_estado.set(estado)
            # Extras si existen
            genero = fila[5] if len(fila) > 5 else ""
            actividades = fila[6] if len(fila) > 6 else ""
            self.var_genero.set(genero)
            self.var_actividades.set(actividades)
            self.actualizar_indicador_estado(promedio)
    
    def guardar_csv(self):
        """Guarda los datos en un archivo CSV"""
        try:
            if not self.datos_estudiantes:
                messagebox.showwarning("Advertencia", "No hay datos para guardar.")
                return
            
            archivo = filedialog.asksaveasfilename(
                title="Guardar archivo CSV",
                defaultextension=".csv",
                filetypes=[("Archivos CSV", "*.csv"), ("Todos los archivos", "*.*")]
            )
            
            if archivo:
                csv_helpers.CSVHelpers.guardar_csv(archivo, self.datos_estudiantes)
                messagebox.showinfo("Éxito", "Datos guardados exitosamente.")
                self.log_mensaje(f"Datos guardados en: {os.path.basename(archivo)}")
        except Exception as e:
            messagebox.showerror("Error", f"Error al guardar el archivo: {str(e)}")
            self.log_mensaje(f"Error al guardar archivo: {str(e)}")
    
    def buscar_estudiante(self):
        """Busca un estudiante por nombre"""
        nombre = self.var_buscar.get().strip()
        if not nombre:
            messagebox.showwarning("Advertencia", "Por favor ingrese un nombre para buscar.")
            return
        try:
            indice = csv_helpers.ArrayHelpers.buscar_estudiante_por_nombre(self.datos_estudiantes, nombre)
            if indice != -1 and indice > 0:
                items = self.tree.get_children()
                if indice - 1 < len(items):
                    self.tree.selection_set(items[indice - 1])
                    self.tree.see(items[indice - 1])
                    self.listbox_nombres.selection_clear(0, tk.END)
                    self.listbox_nombres.selection_set(indice - 1)
                    self.log_mensaje(f"Estudiante '{nombre}' encontrado.")
            else:
                messagebox.showinfo("Búsqueda", f"No se encontró el estudiante '{nombre}'.")
                self.log_mensaje(f"Búsqueda sin resultados para: {nombre}")
        except Exception as e:
            messagebox.showerror("Error", f"Error en la búsqueda: {str(e)}")
            self.log_mensaje(f"Error en búsqueda: {str(e)}")
    
    # ============ ENVÍO DE CORREO ============
    def enviar_correo(self):
        """Envía un correo con la información del estudiante seleccionado"""
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("Advertencia", "Seleccione un estudiante en la pestaña Visualización.")
            self.notebook.select(self.tab_visualizacion)
            return
        
        email_destino = self.var_email_destino.get().strip()
        if not email_helpers.EmailHelpers.es_email_valido(email_destino):
            messagebox.showerror("Error de validación", "Ingrese un email válido.")
            return
        
        dominios_permitidos = list(self.listbox_dominios.get(0, tk.END)) if hasattr(self, 'listbox_dominios') else []
        if not email_helpers.EmailHelpers.dominio_permitido(email_destino, dominios_permitidos):
            messagebox.showwarning("Dominio no permitido", 
                                 "El dominio del email no está en la lista de dominios permitidos.")
            return
        
        try:
            archivo_adjunto = self.crear_archivo_adjunto()
            asunto = self.var_asunto.get()
            cuerpo = self.text_cuerpo.get(1.0, tk.END).strip()
            email_helpers.EmailHelpers.enviar_correo(
                email_destino, asunto, cuerpo, archivo_adjunto
            )
            messagebox.showinfo("Éxito", "Correo enviado exitosamente.")
            self.log_mensaje(f"Correo enviado a: {email_destino}")
        except Exception as e:
            messagebox.showerror("Error", f"Error al enviar el correo: {str(e)}")
            self.log_mensaje(f"Error al enviar correo: {str(e)}")
    
    def crear_archivo_adjunto(self) -> Optional[str]:
        """Genera un archivo TXT profesional con los datos del estudiante seleccionado"""
        seleccion = self.tree.selection()
        if not seleccion:
            self.log_mensaje("Selecciona un estudiante para generar el adjunto.", "warning")
            return None
        datos = self.tree.item(seleccion[0], 'values')
        if not datos:
            self.log_mensaje("No se encontraron datos del estudiante.", "warning")
            return None
        nombre, edad, nota1, nota2, nota3 = datos
        promedio = round((float(nota1) + float(nota2) + float(nota3)) / 3, 2)
        estado = "APROBADO" if promedio >= 3.0 else "REPROBADO"
        fecha = __import__('datetime').datetime.now().strftime("%d/%m/%Y %H:%M")
        texto = (
            "========================================\n"
            "         INFORME DE ESTUDIANTE          \n"
            "========================================\n"
            f"Nombre     : {nombre}\n"
            f"Edad       : {edad}\n"
            f"Nota 1     : {nota1}\n"
            f"Nota 2     : {nota2}\n"
            f"Nota 3     : {nota3}\n"
            "----------------------------------------\n"
            f"Promedio   : {promedio:.2f}\n"
            f"Estado     : {estado}\n"
            "========================================\n"
            f"Generado por: CUN CORPORACIÓN UNIFICADA DE EDUCACIÓN SUPERIOR\n"
            f"Fecha       : {fecha}\n"
            "----------------------------------------\n"
            "Este informe es confidencial y para uso académico.\n"
            "========================================\n"
        )
        ruta = os.path.join(os.getcwd(), f"datos_estudiante_{nombre.replace(' ', '_')}.txt")
        with open(ruta, "w", encoding="utf-8") as f:
            f.write(texto)
        self.log_mensaje(f"Archivo TXT profesional generado: {ruta}", "success")
        return ruta
    
    # ============ CONFIGURACIÓN EMAIL ============
    def configurar_email(self):
        """Abre ventana de configuración de email"""
        ConfiguracionEmailWindow(self.root, self.log_mensaje)

class ConfiguracionEmailWindow:
    """Ventana de configuración de email con diseño profesional"""
    
    def __init__(self, parent, log_callback):
        self.parent = parent
        self.log_callback = log_callback
        
        # Crear ventana
        self.window = tk.Toplevel(parent)
        self.window.title("⚙️ Configuración de Email")
        self.window.geometry("500x450")
        self.window.resizable(False, False)
        self.window.transient(parent)
        self.window.grab_set()
        self.window.configure(bg=COLORS['light'])
        
        # Centrar ventana
        self.window.geometry("+%d+%d" % (parent.winfo_rootx() + 50, parent.winfo_rooty() + 50))
        
        self.configurar_interfaz()
        self.cargar_configuracion_actual()
    
    def configurar_interfaz(self):
        """Configura la interfaz profesional de la ventana de configuración"""
        # Header
        header_frame = ttk.Frame(self.window, style='Header.TFrame')
        header_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(header_frame, text="⚙️ Configuración de Email", 
                 style='Title.TLabel').pack(pady=15)
        
        # Frame principal
        main_frame = ttk.Frame(self.window, style='Card.TFrame', padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 15))
        
        # Sección SMTP
        smtp_frame = ttk.LabelFrame(main_frame, text="📤 Configuración SMTP (Envío)", 
                                   style='Card.TLabelframe', padding=15)
        smtp_frame.pack(fill=tk.X, pady=(0, 15))
        smtp_frame.columnconfigure(1, weight=1)
        
        ttk.Label(smtp_frame, text="🌐 Host:", style='Body.TLabel').grid(row=0, column=0, sticky=tk.W, pady=3)
        self.var_smtp_host = tk.StringVar()
        ttk.Entry(smtp_frame, textvariable=self.var_smtp_host, 
                 style='Professional.TEntry').grid(row=0, column=1, sticky=(tk.W, tk.E), pady=3, padx=(10, 0))
        
        ttk.Label(smtp_frame, text="🔌 Puerto:", style='Body.TLabel').grid(row=1, column=0, sticky=tk.W, pady=3)
        self.var_smtp_port = tk.StringVar()
        ttk.Entry(smtp_frame, textvariable=self.var_smtp_port, 
                 style='Professional.TEntry').grid(row=1, column=1, sticky=(tk.W, tk.E), pady=3, padx=(10, 0))
        
        ttk.Label(smtp_frame, text="👤 Usuario:", style='Body.TLabel').grid(row=2, column=0, sticky=tk.W, pady=3)
        self.var_smtp_user = tk.StringVar()
        ttk.Entry(smtp_frame, textvariable=self.var_smtp_user, 
                 style='Professional.TEntry').grid(row=2, column=1, sticky=(tk.W, tk.E), pady=3, padx=(10, 0))
        
        ttk.Label(smtp_frame, text="🔒 Contraseña:", style='Body.TLabel').grid(row=3, column=0, sticky=tk.W, pady=3)
        self.var_smtp_pass = tk.StringVar()
        ttk.Entry(smtp_frame, textvariable=self.var_smtp_pass, show="*", 
                 style='Professional.TEntry').grid(row=3, column=1, sticky=(tk.W, tk.E), pady=3, padx=(10, 0))
        
        # Sección IMAP
        imap_frame = ttk.LabelFrame(main_frame, text="📥 Configuración IMAP (Recepción)", 
                                   style='Card.TLabelframe', padding=15)
        imap_frame.pack(fill=tk.X, pady=(0, 15))
        imap_frame.columnconfigure(1, weight=1)
        
        ttk.Label(imap_frame, text="🌐 Host:", style='Body.TLabel').grid(row=0, column=0, sticky=tk.W, pady=3)
        self.var_imap_host = tk.StringVar()
        ttk.Entry(imap_frame, textvariable=self.var_imap_host, 
                 style='Professional.TEntry').grid(row=0, column=1, sticky=(tk.W, tk.E), pady=3, padx=(10, 0))
        
        ttk.Label(imap_frame, text="🔌 Puerto:", style='Body.TLabel').grid(row=1, column=0, sticky=tk.W, pady=3)
        self.var_imap_port = tk.StringVar()
        ttk.Entry(imap_frame, textvariable=self.var_imap_port, 
                 style='Professional.TEntry').grid(row=1, column=1, sticky=(tk.W, tk.E), pady=3, padx=(10, 0))
        
        # Botones
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(15, 0))
        
        ttk.Button(button_frame, text="💾 Guardar", style='Success.TButton',
                  command=self.guardar_configuracion).pack(side=tk.LEFT, padx=(0, 8))
        ttk.Button(button_frame, text="🧪 Probar", style='Primary.TButton',
                  command=self.probar_configuracion).pack(side=tk.LEFT, padx=(0, 8))
        ttk.Button(button_frame, text="❌ Cancelar", style='Danger.TButton',
                  command=self.window.destroy).pack(side=tk.RIGHT)
    
    def cargar_configuracion_actual(self):
        email_config = config.config.get_email_config()
        self.var_smtp_host.set(email_config['smtp_host'])
        self.var_smtp_port.set(str(email_config['smtp_port']))
        self.var_smtp_user.set(email_config['smtp_user'])
        self.var_smtp_pass.set(email_config['smtp_pass'])
        self.var_imap_host.set(email_config['imap_host'])
        self.var_imap_port.set(str(email_config['imap_port']))
    
    def guardar_configuracion(self):
        try:
            config.config.update_email_config(
                smtp_host=self.var_smtp_host.get(),
                smtp_port=int(self.var_smtp_port.get()),
                smtp_user=self.var_smtp_user.get(),
                smtp_pass=self.var_smtp_pass.get(),
                imap_host=self.var_imap_host.get(),
                imap_port=int(self.var_imap_port.get())
            )
            messagebox.showinfo("✅ Éxito", "Configuración guardada exitosamente.")
            self.log_callback("Configuración de email actualizada.", "success")
            self.window.destroy()
        except Exception as e:
            messagebox.showerror("❌ Error", f"Error al guardar la configuración: {str(e)}")
            self.log_callback(f"Error al guardar configuración: {str(e)}", "error")
    
    def probar_configuracion(self):
        try:
            self.guardar_configuracion()
            email_destino = self.var_smtp_user.get()
            email_helpers.EmailHelpers.enviar_correo_prueba(email_destino)
            messagebox.showinfo("✅ Éxito", "Correo de prueba enviado exitosamente.")
            self.log_callback("Correo de prueba enviado.", "success")
        except Exception as e:
            messagebox.showerror("❌ Error", f"Error al probar la configuración: {str(e)}")
            self.log_callback(f"Error al probar configuración: {str(e)}", "error")

# ============ MAIN ============
def main():
    root = tk.Tk()
    app = GestorDatosApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
