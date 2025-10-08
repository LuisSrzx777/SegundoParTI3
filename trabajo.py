"""
Sistema de Notificaciones
Patrones aplicados: Observer y Factory Method
Principios SOLID aplicados
"""

from abc import ABC, abstractmethod
from typing import List

# =============================================
# PATRÓN OBSERVER - Interfaces
# =============================================

class IObservador(ABC):
    """Interfaz para los observadores (Principio ISP)"""
    @abstractmethod
    def actualizar(self, mensaje: str, tipo_notificacion: str):
        pass

class ISujeto(ABC):
    """Interfaz para el sujeto observable (Principio ISP)"""
    @abstractmethod
    def agregar_observador(self, observador: IObservador):
        pass
    
    @abstractmethod
    def eliminar_observador(self, observador: IObservador):
        pass
    
    @abstractmethod
    def notificar_observadores(self, mensaje: str, tipo_notificacion: str):
        pass

# =============================================
# PATRÓN FACTORY METHOD - Interfaces
# =============================================

class INotificacion(ABC):
    """Interfaz para las notificaciones (Principio DIP)"""
    @abstractmethod
    def enviar(self, mensaje: str, usuario: 'Usuario') -> bool:
        pass

# =============================================
# IMPLEMENTACIÓN PATRÓN OBSERVER
# =============================================

class NotificacionSubject(ISujeto):
    """Sujeto concreto que mantiene la lista de observadores"""
    
    def __init__(self):
        self._observadores: List[IObservador] = []
    
    def agregar_observador(self, observador: IObservador):
        """Agrega un observador a la lista"""
        if observador not in self._observadores:
            self._observadores.append(observador)
            print(f"✅ {observador.nombre} se ha suscrito al sistema")
    
    def eliminar_observador(self, observador: IObservador):
        """Elimina un observador de la lista"""
        if observador in self._observadores:
            self._observadores.remove(observador)
            print(f"❌ {observador.nombre} se ha dado de baja del sistema")
    
    def notificar_observadores(self, mensaje: str, tipo_notificacion: str):
        """Notifica a todos los observadores (Principio OCP)"""
        print(f"\n📢 Enviando notificación '{tipo_notificacion}': {mensaje}")
        print("-" * 50)
        
        for observador in self._observadores:
            observador.actualizar(mensaje, tipo_notificacion)

# =============================================
# IMPLEMENTACIÓN PATRÓN FACTORY METHOD
# =============================================

class NotificacionFactory:
    """Fábrica para crear notificaciones (Principio SRP)"""
    
    @staticmethod
    def crear_notificacion(tipo: str) -> INotificacion:
        """
        Crea una notificación basada en el tipo solicitado
        Principio OCP - Se pueden agregar nuevos tipos sin modificar este código
        """
        tipo = tipo.lower()
        
        if tipo == "email":
            return EmailNotificacion()
        elif tipo == "sms":
            return SMSNotificacion()
        elif tipo == "push":
            return PushNotificacion()
        elif tipo == "whatsapp":
            return WhatsAppNotificacion()
        else:
            raise ValueError(f"❌ Tipo de notificación no soportado: {tipo}")

# =============================================
# IMPLEMENTACIONES CONCRETAS DE NOTIFICACIONES
# =============================================

class EmailNotificacion(INotificacion):
    """Notificación por correo electrónico"""
    
    def enviar(self, mensaje: str, usuario: 'Usuario') -> bool:
        """Envía notificación por email"""
        print(f"   📧 Email a {usuario.nombre} ({usuario.email}): {mensaje}")
        return True

class SMSNotificacion(INotificacion):
    """Notificación por SMS"""
    
    def enviar(self, mensaje: str, usuario: 'Usuario') -> bool:
        """Envía notificación por SMS"""
        if usuario.telefono:
            print(f"   📱 SMS a {usuario.nombre} ({usuario.telefono}): {mensaje}")
            return True
        else:
            print(f"   ⚠️  {usuario.nombre} no tiene teléfono registrado para SMS")
            return False

class PushNotificacion(INotificacion):
    """Notificación push"""
    
    def enviar(self, mensaje: str, usuario: 'Usuario') -> bool:
        """Envía notificación push"""
        print(f"   🔔 Push a {usuario.nombre}: {mensaje}")
        return True

class WhatsAppNotificacion(INotificacion):
    """Notificación por WhatsApp (nuevo tipo - demostración OCP)"""
    
    def enviar(self, mensaje: str, usuario: 'Usuario') -> bool:
        """Envía notificación por WhatsApp"""
        if usuario.telefono:
            print(f"   💬 WhatsApp a {usuario.nombre}: {mensaje}")
            return True
        else:
            print(f"   ⚠️  {usuario.nombre} no tiene teléfono registrado para WhatsApp")
            return False

# =============================================
# CLASE USUARIO
# =============================================

class Usuario(IObservador):
    """Clase Usuario que actúa como Observador (Principio SRP)"""
    
    def __init__(self, nombre: str, email: str, telefono: str = None):
        self.nombre = nombre
        self.email = email
        self.telefono = telefono
        self._preferencias_notificacion: List[str] = []
    
    def actualizar(self, mensaje: str, tipo_notificacion: str):
        """
        Método llamado cuando el sujeto notifica cambios
        Principio LSP - Puede ser sustituido por cualquier IObservador
        """
        if tipo_notificacion in self._preferencias_notificacion:
            try:
                notificacion = NotificacionFactory.crear_notificacion(tipo_notificacion)
                notificacion.enviar(mensaje, self)
            except ValueError as e:
                print(f"   ❌ Error para {self.nombre}: {e}")
    
    def suscribir_notificacion(self, tipo: str):
        """Suscribe al usuario a un tipo de notificación"""
        if tipo not in self._preferencias_notificacion:
            self._preferencias_notificacion.append(tipo)
            print(f"   👤 {self.nombre} suscrito a {tipo}")
    
    def desuscribir_notificacion(self, tipo: str):
        """Desuscribe al usuario de un tipo de notificación"""
        if tipo in self._preferencias_notificacion:
            self._preferencias_notificacion.remove(tipo)
            print(f"   👤 {self.nombre} desuscrito de {tipo}")
    
    def obtener_preferencias(self) -> List[str]:
        """Retorna las preferencias de notificación del usuario"""
        return self._preferencias_notificacion.copy()
    
    def __str__(self):
        return f"Usuario: {self.nombre} ({self.email})"

# =============================================
# SISTEMA PRINCIPAL Y DEMOSTRACIÓN
# =============================================

class SistemaNotificaciones:
    """Clase principal del sistema que coordina todos los componentes"""
    
    def __init__(self):
        self.sujeto = NotificacionSubject()
    
    def demostrar_funcionamiento(self):
        """Demuestra el funcionamiento completo del sistema"""
        
        print("🚀 INICIANDO SISTEMA DE NOTIFICACIONES")
        print("=" * 60)
        
        # Crear usuarios
        usuario1 = Usuario("josesito", "pepe@gmail", "+1234567890")
        usuario2 = Usuario("Kevin Gay", "gaykevin@hotmail.com", "+1987654321")
        usuario3 = Usuario("Brandon Alejandro", "brandon@utculiacan.com")
        usuario4 = Usuario("Emilio", "emilio@gmail.com", "+1122334455")
        
        print("\n👥 USUARIOS CREADOS:")
        print(f"   - {usuario1}")
        print(f"   - {usuario2}")
        print(f"   - {usuario3}")
        print(f"   - {usuario4}")
        
        # Configurar preferencias de notificación
        print("\n🎯 CONFIGURANDO PREFERENCIAS:")
        usuario1.suscribir_notificacion("email")
        usuario1.suscribir_notificacion("sms")
        usuario1.suscribir_notificacion("whatsapp")
        
        usuario2.suscribir_notificacion("push")
        usuario2.suscribir_notificacion("sms")
        
        usuario3.suscribir_notificacion("email")
        usuario3.suscribir_notificacion("push")
        
        usuario4.suscribir_notificacion("whatsapp")
        usuario4.suscribir_notificacion("email")
        usuario4.suscribir_notificacion("sms")
        
        # Suscribir usuarios al sistema
        print("\n📝 SUSCRIBIENDO USUARIOS AL SISTEMA:")
        self.sujeto.agregar_observador(usuario1)
        self.sujeto.agregar_observador(usuario2)
        self.sujeto.agregar_observador(usuario3)
        self.sujeto.agregar_observador(usuario4)
        
        # Demostración 1: Notificación general por email
        print("\n" + "=" * 60)
        print("1. NOTIFICACIÓN GENERAL POR EMAIL")
        self.sujeto.notificar_observadores(
            "Nueva actualización del sistema disponible - Versión 2.1.0", 
            "email"
        )
        
        # Demostración 2: Notificación urgente por SMS
        print("\n" + "=" * 60)
        print("2. NOTIFICACIÓN URGENTE POR SMS")
        self.sujeto.notificar_observadores(
            "⚠️  Alerta de seguridad: Por favor verifique su cuenta", 
            "sms"
        )
        
        # Demostración 3: Notificación promocional por Push
        print("\n" + "=" * 60)
        print("3. NOTIFICACIÓN PROMOCIONAL POR PUSH")
        self.sujeto.notificar_observadores(
            "🎉 ¡Oferta especial! 50% de descuento en todos los productos", 
            "push"
        )
        
        # Demostración 4: Nuevo tipo de notificación (WhatsApp) - Principio OCP
        print("\n" + "=" * 60)
        print("4. NUEVO TIPO DE NOTIFICACIÓN (WHATSAPP) - DEMOSTRACIÓN OCP")
        self.sujeto.notificar_observadores(
            "💬 Mensaje importante a través de WhatsApp", 
            "whatsapp"
        )
        
        # Demostración 5: Desuscripción y efecto
        print("\n" + "=" * 60)
        print("5. DEMOSTRACIÓN DE DESUSCRIPCIÓN")
        usuario1.desuscribir_notificacion("sms")
        usuario4.desuscribir_notificacion("email")
        
        print("\n🔔 ENVIANDO NOTIFICACIÓN POST-DESUSCRIPCIÓN:")
        self.sujeto.notificar_observadores(
            "Mensaje después de cambios en preferencias", 
            "sms"
        )
        
        # Demostración 6: Eliminar usuario completamente
        print("\n" + "=" * 60)
        print("6. ELIMINACIÓN COMPLETA DE USUARIO")
        self.sujeto.eliminar_observador(usuario3)
        
        print("\n🔔 ENVIANDO NOTIFICACIÓN POST-ELIMINACIÓN:")
        self.sujeto.notificar_observadores(
            "Mensaje después de eliminar usuario", 
            "email"
        )
        
        # Resumen final
        print("\n" + "=" * 60)
        print("📊 RESUMEN FINAL DEL SISTEMA")
        print("=" * 60)
        
        usuarios_activos = [usuario1, usuario2, usuario4]
        for usuario in usuarios_activos:
            preferencias = usuario.obtener_preferencias()
            print(f"   👤 {usuario.nombre}: {', '.join(preferencias) if preferencias else 'Sin preferencias'}")
        
        print(f"\n✅ Sistema funcionando correctamente con {len(usuarios_activos)} usuarios activos")
        print("🎯 Patrones aplicados: Observer, Factory Method")
        print("📐 Principios SOLID: S, O, L, I, D")

# =============================================
# EJECUCIÓN PRINCIPAL
# =============================================

if __name__ == "__main__":
    # Crear y ejecutar el sistema
    sistema = SistemaNotificaciones()
    sistema.demostrar_funcionamiento()
    
    # Demostración adicional de la fábrica
    print("\n" + "=" * 60)
    print("🔧 DEMOSTRACIÓN ADICIONAL DE FÁBRICA DE NOTIFICACIONES")
    print("=" * 60)
    
    # Probar la fábrica directamente
    try:
        notif_email = NotificacionFactory.crear_notificacion("email")
        notif_sms = NotificacionFactory.crear_notificacion("sms")
        notif_push = NotificacionFactory.crear_notificacion("push")
        notif_whatsapp = NotificacionFactory.crear_notificacion("whatsapp")
        
        usuario_test = Usuario("Usuario Test", "test@ejemplo.com", "+123456789")
        
        print("✅ Todas las notificaciones creadas exitosamente:")
        notif_email.enviar("Test de fábrica", usuario_test)
        notif_sms.enviar("Test de fábrica", usuario_test)
        notif_push.enviar("Test de fábrica", usuario_test)
        notif_whatsapp.enviar("Test de fábrica", usuario_test)
        
        # Probar tipo inválido
        try:
            notif_invalida = NotificacionFactory.crear_notificacion("telegram")
        except ValueError as e:
            print(f"❌ Correctamente capturado: {e}")
            
    except Exception as e:
        print(f"❌ Error inesperado: {e}")