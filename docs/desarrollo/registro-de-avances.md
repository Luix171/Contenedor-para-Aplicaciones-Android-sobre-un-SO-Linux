# Registro de avances técnicos — Android-SystemBox

## 1. Propósito

Aquí se lleva el historial técnico del proyecto: avances, decisiones, pruebas,
limitaciones y pendientes.

## 2. Entorno de desarrollo

### Equipo y virtualización

- Sistema físico: Windows.
- Hipervisor: Oracle VirtualBox.
- Sistema invitado: Debian 13.
- Arquitectura objetivo: x86_64.

### Datos históricos de instalación

El registro técnico del 23/11/2026 dejó asentado:

- Debian 13.8.
- Kernel 6.12.118+deb13-amd64.
- Entorno gráfico GNOME.
- Disco virtual de alrededor de 64.4 GB.
- Partición EFI: /dev/sda1.
- Partición raíz: /dev/sda2.
- Partición de datos: /dev/sda3, montada en /data.
- Sin partición swap independiente.

Estos datos son históricos; conviene contrastarlos con el estado actual del
sistema antes de tomarlos como mediciones vigentes.

## 3. Repositorio y control de versiones

- Plataforma: GitHub.
- Repositorio:
  https://github.com/Luix171/Contenedor-para-Aplicaciones-Android-sobre-un-SO-Linux
- Rama principal: main.
- Remoto: origin.

Última revisión reportada el 11/12/2026:

- Rama main al día con origin/main.
- Árbol de trabajo limpio.
- Sin cambios pendientes por commitear.

Commits vistos:

- ec9230b — Cambio en el doc de arquitectura.md.
- ae0cc71 — Cambio del nombre del sistema.
- 654da73 — Inicialización del proyecto Sistemas Operativos.
- 1e274a2 — Initial commit.

## 4. Avances técnicos registrados

### 4.1 Instalación de Debian

Estado: implementado según el registro técnico previo.

Se instaló Debian 13 en VirtualBox con entorno gráfico GNOME, y quedaron
registradas las particiones EFI, raíz y datos.

### 4.2 Preparación de herramientas

Estado: requiere verificación actual.

Se anotó la preparación de herramientas de desarrollo. Debe revisarse en la
máquina actual si están disponibles y qué versiones tienen antes de apoyarse
en ellas.

### 4.3 Waydroid y Android

Estado: iniciado y con interfaz visible en las pruebas.

Versiones registradas:

- Waydroid 1.6.3.
- Android 13 x86_64.

Ya se logró levantar el entorno Android dentro de Debian.

### 4.4 Integración gráfica

Estado: funcionamiento observado.

Se usó SwiftShader para renderizado por software debido a las limitaciones
gráficas de VirtualBox.

## 5. Auditoría inicial pendiente

Se hará una auditoría de solo lectura para fijar una línea base del entorno.

Puntos a revisar:

1. Distribución, kernel y virtualización.
2. Estado del servicio Waydroid.
3. Procesos de Android y Waydroid.
4. Dispositivos Binder.
5. Dispositivos zRAM.
6. Montajes y sistemas de archivos.
7. Sockets Wayland.
8. Memoria y swap.
9. Namespaces y cgroups.

## 6. Próximos pasos

1. Terminar la auditoría inicial del entorno actual.
2. Guardar los resultados y evidencias.
3. Comprobar Binder y los mecanismos de memoria compartida.
4. Revisar namespaces y cgroups.
5. Configurar y medir zRAM.
6. Estudiar y comprobar lmkd.
7. Implementar y probar las políticas de seguridad.
8. Preparar pruebas controladas de aislamiento y presión de memoria.

## 7. Historial de actualizaciones

### 11/12/2026 — Primera consolidación documental

- Actualización del README.
- Actualización de la arquitectura.
- Creación del registro cronológico de avances.
- Incorporación del criterio de observabilidad y verificación.
- Registro de Waydroid 1.6.3, Android 13 x86_64 y SwiftShader como avances
  reportados.
- Auditoría técnica inicial aún pendiente.
