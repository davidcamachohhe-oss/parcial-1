"""
Módulo para manejo de correos electrónicos
Equivalente a EmailHelpers.cs y EmailReceiver.cs en la versión C#
"""

import smtplib
import imaplib
import re
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from typing import List, Dict, Optional
from datetime import datetime
import config

class EmailHelpers:
    """Clase para manejo de envío de correos electrónicos"""
    
    @staticmethod
    def es_email_valido(email: str) -> bool:
        """
        Valida si un email tiene formato válido
        
        Args:
            email: Email a validar
            
        Returns:
            True si el email es válido, False en caso contrario
        """
        if not email or not email.strip():
            return False
        
        try:
            # Patrón básico de validación de email
            patron = r'^[^@\s]+@[^@\s]+\.[^@\s]+$'
            return bool(re.match(patron, email, re.IGNORECASE))
        except:
            return False
    
    @staticmethod
    def dominio_permitido(email: str, dominios_permitidos: List[str]) -> bool:
        """
        Verifica si el dominio del email está en la lista de dominios permitidos
        
        Args:
            email: Email a verificar
            dominios_permitidos: Lista de dominios permitidos
            
        Returns:
            True si el dominio está permitido, False en caso contrario
        """
        if not email or not dominios_permitidos:
            return False
        
        try:
            partes = email.split('@')
            if len(partes) != 2:
                return False
            
            dominio = partes[1].lower()
            return dominio in [d.lower() for d in dominios_permitidos]
        except:
            return False
    
    @staticmethod
    def enviar_correo(destinatario: str, asunto: str, cuerpo: str, 
                     ruta_adjunto: Optional[str] = None) -> None:
        """
        Envía un correo electrónico con adjunto opcional
        
        Args:
            destinatario: Email del destinatario
            asunto: Asunto del correo
            cuerpo: Cuerpo del correo
            ruta_adjunto: Ruta del archivo adjunto (opcional)
            
        Raises:
            Exception: Cuando ocurre un error al enviar el correo
        """
        try:
            # Obtener configuración
            email_config = config.config.get_email_config()
            
            # Validar que tenemos las credenciales necesarias
            if not email_config['smtp_user'] or not email_config['smtp_pass']:
                raise Exception(
                    "Las credenciales SMTP no están configuradas. "
                    "Configure las variables de entorno SMTP_USER y SMTP_PASS, "
                    "o edite el archivo config.ini con sus credenciales."
                )
            
            # Crear mensaje
            mensaje = MIMEMultipart()
            mensaje['From'] = email_config['smtp_user']
            mensaje['To'] = destinatario
            mensaje['Subject'] = asunto
            
            # Agregar cuerpo del mensaje
            mensaje.attach(MIMEText(cuerpo, 'plain', 'utf-8'))
            
            # Agregar adjunto si se proporciona
            if ruta_adjunto and os.path.exists(ruta_adjunto):
                with open(ruta_adjunto, "rb") as adjunto:
                    parte = MIMEBase('application', 'octet-stream')
                    parte.set_payload(adjunto.read())
                
                encoders.encode_base64(parte)
                parte.add_header(
                    'Content-Disposition',
                    f'attachment; filename= {os.path.basename(ruta_adjunto)}'
                )
                mensaje.attach(parte)
            
            # Conectar y enviar
            with smtplib.SMTP(email_config['smtp_host'], email_config['smtp_port']) as servidor:
                servidor.starttls()
                servidor.login(email_config['smtp_user'], email_config['smtp_pass'])
                servidor.send_message(mensaje)
                
        except Exception as e:
            raise Exception(f"Error al enviar el correo: {str(e)}")
    
    @staticmethod
    def enviar_correo_prueba(destinatario: str) -> None:
        """
        Envía un correo de prueba para verificar la configuración
        
        Args:
            destinatario: Email del destinatario
        """
        asunto = "Correo de Prueba - Gestor de Datos"
        cuerpo = (f"Este es un correo de prueba enviado el {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}.\n\n"
                 "Si recibes este correo, la configuración SMTP está funcionando correctamente.\n\n"
                 "Saludos,\nSistema Gestor de Datos")
        
        EmailHelpers.enviar_correo(destinatario, asunto, cuerpo)
    
    @staticmethod
    def validar_configuracion_smtp() -> bool:
        """
        Valida la configuración SMTP sin enviar un correo real
        
        Returns:
            True si la configuración es válida, False en caso contrario
        """
        try:
            email_config = config.config.get_email_config()
            return bool(email_config['smtp_host'] and 
                       email_config['smtp_port'] and 
                       email_config['smtp_user'] and 
                       email_config['smtp_pass'])
        except:
            return False
    
    @staticmethod
    def obtener_info_configuracion() -> str:
        """
        Obtiene información sobre la configuración SMTP actual
        
        Returns:
            String con información de configuración (sin mostrar contraseñas)
        """
        try:
            email_config = config.config.get_email_config()
            configurado = EmailHelpers.validar_configuracion_smtp()
            
            info = f"""Host: {email_config['smtp_host']}
Puerto: {email_config['smtp_port']}
Usuario: {email_config['smtp_user'] if configurado else 'No configurado'}
Estado: {'Configurado' if configurado else 'No configurado'}"""
            
            return info
        except Exception as e:
            return f"Error al obtener configuración: {str(e)}"

class EmailReceiver:
    """Clase para manejo de recepción de correos electrónicos"""
    
    @staticmethod
    def leer_correos_imap(host: str, puerto: int, usar_ssl: bool, 
                         usuario: str, contraseña: str, max_correos: int = 10) -> List[Dict]:
        """
        Lee correos desde un servidor IMAP
        
        Args:
            host: Host del servidor IMAP
            puerto: Puerto del servidor (generalmente 993 para SSL)
            usar_ssl: Si usar SSL/TLS
            usuario: Usuario de email
            contraseña: Contraseña o contraseña de aplicación
            max_correos: Número máximo de correos a leer
            
        Returns:
            Lista de diccionarios con información de correos
        """
        correos = []
        
        try:
            if usar_ssl:
                servidor = imaplib.IMAP4_SSL(host, puerto)
            else:
                servidor = imaplib.IMAP4(host, puerto)
            
            servidor.login(usuario, contraseña)
            servidor.select('INBOX')
            
            # Buscar todos los correos
            tipo, datos = servidor.search(None, 'ALL')
            ids_correos = datos[0].split()
            
            # Obtener los últimos correos
            ids_recientes = ids_correos[-max_correos:] if len(ids_correos) > max_correos else ids_correos
            
            for id_correo in ids_recientes:
                tipo, datos = servidor.fetch(id_correo, '(RFC822)')
                mensaje_raw = datos[0][1]
                
                # Decodificar el mensaje
                mensaje = mensaje_raw.decode('utf-8', errors='ignore')
                
                # Extraer información básica
                info_correo = EmailReceiver._extraer_info_correo(mensaje)
                correos.append(info_correo)
            
            servidor.close()
            servidor.logout()
            
        except Exception as e:
            raise Exception(f"Error al leer correos IMAP: {str(e)}")
        
        return correos
    
    @staticmethod
    def leer_correos_configuracion(max_correos: int = 10) -> List[Dict]:
        """
        Lee correos usando la configuración del config.ini
        
        Args:
            max_correos: Número máximo de correos a leer
            
        Returns:
            Lista de diccionarios con información de correos
        """
        try:
            email_config = config.config.get_email_config()
            
            if not email_config['smtp_user'] or not email_config['smtp_pass']:
                raise Exception(
                    "Las credenciales de email no están configuradas. "
                    "Configure las variables de entorno SMTP_USER y SMTP_PASS, "
                    "o edite el archivo config.ini con sus credenciales."
                )
            
            return EmailReceiver.leer_correos_imap(
                email_config['imap_host'], 
                email_config['imap_port'], 
                True, 
                email_config['smtp_user'], 
                email_config['smtp_pass'], 
                max_correos
            )
        except Exception as e:
            raise Exception(f"Error al leer correos con configuración: {str(e)}")
    
    @staticmethod
    def _extraer_info_correo(mensaje: str) -> Dict:
        """
        Extrae información básica de un mensaje de correo
        
        Args:
            mensaje: Mensaje de correo en formato raw
            
        Returns:
            Diccionario con información del correo
        """
        info = {
            'asunto': 'Sin asunto',
            'remitente': 'Desconocido',
            'fecha': datetime.now(),
            'tiene_adjuntos': False,
            'numero_adjuntos': 0,
            'vista_previa': ''
        }
        
        try:
            lineas = mensaje.split('\n')
            
            for linea in lineas:
                linea = linea.strip()
                
                if linea.startswith('Subject:'):
                    info['asunto'] = linea[8:].strip()
                elif linea.startswith('From:'):
                    info['remitente'] = linea[5:].strip()
                elif linea.startswith('Date:'):
                    try:
                        fecha_str = linea[5:].strip()
                        # Intentar parsear la fecha (formato simplificado)
                        info['fecha'] = datetime.now()  # Por simplicidad
                    except:
                        pass
                elif linea.startswith('Content-Type:') and 'multipart' in linea:
                    info['tiene_adjuntos'] = True
                    info['numero_adjuntos'] = 1  # Simplificado
            
            # Extraer vista previa del cuerpo
            cuerpo_inicio = mensaje.find('\n\n')
            if cuerpo_inicio != -1:
                cuerpo = mensaje[cuerpo_inicio:].strip()
                # Limpiar el cuerpo
                cuerpo = re.sub(r'[^\w\s]', ' ', cuerpo)
                cuerpo = ' '.join(cuerpo.split())
                info['vista_previa'] = cuerpo[:100] + '...' if len(cuerpo) > 100 else cuerpo
            
        except Exception as e:
            # Si hay error, usar valores por defecto
            pass
        
        return info
    
    @staticmethod
    def verificar_conectividad_imap(host: str, puerto: int, usar_ssl: bool) -> bool:
        """
        Verifica la conectividad con el servidor IMAP
        
        Args:
            host: Host del servidor
            puerto: Puerto del servidor
            usar_ssl: Si usar SSL
            
        Returns:
            True si la conexión es exitosa
        """
        try:
            if usar_ssl:
                servidor = imaplib.IMAP4_SSL(host, puerto)
            else:
                servidor = imaplib.IMAP4(host, puerto)
            
            servidor.logout()
            return True
        except:
            return False
    
    @staticmethod
    def obtener_info_configuracion_recepcion() -> str:
        """
        Obtiene información sobre la configuración de recepción
        
        Returns:
            String con información de configuración
        """
        try:
            email_config = config.config.get_email_config()
            configurado = EmailHelpers.validar_configuracion_smtp()
            
            return f"""Servidor IMAP: {email_config['imap_host']}
Puerto IMAP: {email_config['imap_port']}
Usuario: {email_config['smtp_user'] if configurado else 'No configurado'}
Estado: {'Configurado' if configurado else 'No configurado'}"""
        except Exception as e:
            return f"Error al obtener configuración: {str(e)}"
