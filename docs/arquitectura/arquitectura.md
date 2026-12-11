# Arquitectura de Android-SystemBox

## 1. Visión general

Android-SystemBox estudia cómo corre Android sobre un Linux x86_64 usando
Waydroid.

La arquitectura se organiza por capas para entender mejor las dependencias,
inspeccionar cada pieza y evaluar cómo se manejan el aislamiento y los recursos.

Lo descrito refleja el entorno de desarrollo actual y lo que se planea
evaluar; no implica que todo esté ya implementado o comprobado.

## 2. Capas del sistema

### 2.1 Equipo físico

Computadora física con Windows como sistema anfitrión.

### 2.2 Virtualización

Oracle VirtualBox provee la máquina virtual donde corre el entorno Linux.

### 2.3 Sistema Linux invitado

Debian 13 de 64 bits en arquitectura x86_64.

Hasta ahora se utiliza el kernel que viene empaquetado en Debian; no se ha
documentado la compilación de un kernel propio.

### 2.4 Entorno de ejecución Android

Waydroid aporta el entorno para ejecutar Android mediante mecanismos de
contenedorización sobre Linux.

Versión registrada en pruebas: Waydroid 1.6.3.

Versión de Android registrada: Android 13 x86_64.

El arranque de la interfaz de Android ya se logró en el entorno de desarrollo.

### 2.5 Integración gráfica

Wayland conecta gráficamente el entorno Linux con la interfaz de Android.

En las pruebas sobre VirtualBox se ha usado SwiftShader para renderizar por
software. Esto no debe tratarse como aceleración gráfica por hardware.

## 3. Componentes internos y estado

Para clasificar el avance se utilizan estos estados:

- Implementado: ya existe una instalación o configuración realizada.
- Por verificar: se sabe que está presente o se empezó a revisar, pero aún
  falta una prueba funcional suficiente.
- Pendiente: todavía no se ha implementado ni comprobado.

| Componente | Estado registrado | Trabajo pendiente |
|---|---|---|
| Debian 13 | Implementado | Registrar versión actual |
| Kernel Linux | Implementado | Inspeccionar configuración |
| VirtualBox | Implementado | Registrar recursos asignados |
| Waydroid 1.6.3 | Implementado | Auditar procesos y contenedor |
| Android 13 x86_64 | Implementado | Documentar pruebas |
| Wayland | Implementado en el entorno | Inspeccionar sockets y procesos |
| SwiftShader | Utilizado | Documentar configuración |
| Binder IPC | Por verificar | Comprobar dispositivo y funcionamiento |
| Ashmem / alternativa | Pendiente de verificar | Identificar mecanismo disponible |
| zRAM | Pendiente | Configurar y medir |
| cgroups v2 | Pendiente de auditar | Inspeccionar jerarquía y límites |
| lmkd | Pendiente de auditar | Comprobar funcionamiento y configuración |
| Seccomp-BPF | Pendiente | Identificar perfiles y realizar pruebas |
| AppArmor | Pendiente | Comprobar estado y políticas |
| Sockets UNIX | Pendiente de auditar | Identificar comunicaciones relevantes |
| Auditoría de syscalls | Pendiente | Definir alcance e instrumentación |

Estos estados representan una foto inicial de la documentación. Deberán
actualizarse a medida que lleguen las evidencias de las auditorías.

## 4. Comunicación entre procesos

Binder IPC es clave para que se comuniquen los componentes de Android.
Deben diferenciarse tres aspectos:

1. Que exista el dispositivo o la interfaz Binder.
2. Que el kernel tenga disponible el soporte correspondiente.
3. Que la comunicación entre procesos funcione de manera efectiva.

## 5. Gestión de memoria y recursos

- zRAM: compresión de páginas de memoria dentro de un dispositivo de bloques
  en RAM.
- cgroups v2: organización y limitación de recursos para los procesos.
- lmkd: manejo de procesos cuando existe presión de memoria.

## 6. Seguridad y aislamiento

Se revisarán:

- Namespaces de Linux.
- cgroups v2.
- Seccomp-BPF.
- AppArmor.
- Sockets UNIX.
- Permisos y límites del contenedor.

La evaluación detallará hasta dónde llega el aislamiento real y qué
operaciones se observan o se bloquean.

No se afirmará que el sistema es completamente hermético o invulnerable, ni
que existe visibilidad absoluta sobre todos sus procesos y comunicaciones.

## 7. Observabilidad y auditoría

Para inspeccionar se usarán herramientas del sistema Linux, logs, interfaces del
kernel y pruebas controladas.

Algunas de las herramientas previstas son:

- ps y top.
- free.
- findmnt.
- lsblk.
- systemctl y journalctl.
- strace.
- Interfaces de /proc y /sys.
- Herramientas para revisar cgroups.

En cada auditoría quedará claro qué se puede observar, qué queda fuera de
vista y qué límites tiene la herramienta utilizada.
