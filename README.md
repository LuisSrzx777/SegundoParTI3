# SegundoParTI3
Sistema de Notificaciones con Patrones de Diseño
Descripción del Proyecto

Este proyecto implementa un Sistema de Notificaciones que permite enviar mensajes a los usuarios a través de diferentes canales: correo electrónico, SMS y notificaciones push.

El objetivo principal es aplicar los patrones de diseño Observer y Factory Method, junto con los principios SOLID, para construir un sistema extensible, mantenible y orientado a objetos.

Objetivos

Aplicar diseño orientado a objetos y patrones de diseño comunes.

Implementar una arquitectura desacoplada mediante interfaces y clases específicas.

Permitir la suscripción y desuscripción dinámica de usuarios a notificaciones.

Simular el envío de mensajes usando distintos canales (email, SMS, push).

Estructura del Proyecto
notificaciones/
├── main.py
├── usuario.py
├── observador.py
├── notificacion.py
├── notificaciones/
│   ├── interfaz_notificacion.py
│   ├── email_notificacion.py
│   ├── sms_notificacion.py
│   ├── push_notificacion.py
│   └── notificacion_factory.py
└── README.md

Patrones de Diseño Aplicados
🧭 Observer

Usuario implementa la interfaz IObservador, permitiendo que reciba actualizaciones.

Notificacion actúa como el Sujeto, manteniendo una lista de observadores (usuarios) y notificándolos cuando hay un mensaje nuevo.

🏭 Factory Method

Se define la interfaz INotificacion con el método enviar(mensaje: str).

Clases concretas como EmailNotificacion, SMSNotificacion y PushNotificacion implementan esta interfaz.

La clase NotificacionFactory implementa el método crearNotificacion(tipo: str) para crear el tipo deseado de notificación sin acoplar el código a clases específicas.

Principios SOLID Aplicados
Principio	Aplicación
Single Responsibility	Cada clase tiene una única responsabilidad: Usuario, Notificación, Tipos de envío.
Open/Closed	Se pueden agregar nuevos canales sin modificar las clases existentes.
Liskov Substitution	Las subclases de notificación pueden sustituir a la interfaz sin errores.
Interface Segregation	Se crean interfaces específicas (INotificacion, IObservador).
Dependency Inversion	El código depende de abstracciones (interfaces) y no de clases concretas.





Cómo Ejecutar

Clona el repositorio:

git clone https://github.com/tuusuario/notificaciones.git
cd notificaciones


Ejecuta el script principal:

python main.py
