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

---

## 8. Actualización técnica — 25/12/2026

Esta sección incorpora los resultados de la optimización experimental de las
imágenes Android de Waydroid. Complementa los registros anteriores; no los
reemplaza ni modifica retroactivamente sus fechas.

### 8.1 Alcance

La intervención se limitó a imágenes experimentales bajo:

`/var/lib/waydroid/experimentos`

No se modificaron Debian, el kernel anfitrión, VirtualBox ni las imágenes
originales de referencia. Se conservaron respaldos.

### 8.2 Optimización de system.img

Se retiraron ocho aplicaciones preinstaladas:

- Gallery2
- Aperture
- DeskClock
- Etar
- Jelly
- Backgrounds
- Recorder
- ExactCalculator

También se retiraron:

- `com.android.deskclock_allowlist.xml`
- `com.android.deskclock_default-permissions.xml`
- `org.lineageos.etar.allowlist.xml`

Resultado:

- Tamaño: 1.802.240.000 bytes.
- Comprobación ext4 final: `e2fsck -fn`, sin errores reportados.
- Archivos: 4.804/4.928.
- Bloques: 432.963/440.000.
- La imagen activa `images-test/system.img` coincide con
  `system-pruned-work.img`.
- Se conserva `images-test/system.img.pre-pruned` como respaldo.

### 8.3 Reconstrucción de vendor.img

Se reconstruyó una imagen ext4 experimental y se retiraron `libLLVM22.so` y
`libgallium_dri.so` de las rutas lib/lib64.

Resultado:

- Tamaño: 402.653.184 bytes (384 MiB).
- Se conservaron los componentes gráficos restantes, incluidos los elementos
  necesarios identificados durante las pruebas.
- No se retiraron `vulkan.pastel`, componentes mapper/gralloc ni controladores
  Vulkan adicionales Radeon/LVP.

### 8.4 Inventario de imágenes y hashes

| Elemento | Tamaño | SHA-256 |
|---|---:|---|
| images-test/system.img | 1.802.240.000 | `d5351b0b4488c1c0c28c276a4b4afef7d52efa75d37106551e5c6232a29415cb` |
| system-pruned-work.img | 1.802.240.000 | `d5351b0b4488c1c0c28c276a4b4afef7d52efa75d37106551e5c6232a29415cb` |
| system.img.pre-pruned | 1.827.717.120 | `30c87ee44412fee4f5017371a6bb6b7c6941d3021853f0adab4a249da8a9455ab` |
| images-test/vendor.img | 402.653.184 | `608607c71ac235e98299778fc52addece4f19b73e8e4f58a399e1d7b220a6418` |
| vendor-rebuilt.img | 402.653.184 | `608607c71ac235e98299778fc52addece4f19b73e8e4f58a399e1d7b220a6418` |

Los hashes se transcriben de las salidas de terminal compartidas el 25/12/2026.

### 8.5 Configuración y estado operativo

La configuración de `/var/lib/waydroid/waydroid.cfg` mantiene:

- `images_path=/var/lib/waydroid/experimentos/images-test`
- `mount_overlays=True`

En la comprobación del 25/12/2026:

- `waydroid status`: Session STOPPED.
- Vendor type: MAINLINE.
- No se encontraron dispositivos loop asociados a las imágenes inspeccionadas.
- No se encontraron montajes asociados a las rutas auditadas.
- `cmp` confirmó que `images-test/system.img` y `system-pruned-work.img`
  son idénticas.

### 8.6 Pruebas funcionales y límites de evidencia

En un arranque anterior a la última comprobación se alcanzó
`sys.boot_completed=1`. Se revisaron servicios esenciales de Android,
la interfaz del launcher y el funcionamiento gráfico.

La ruta gráfica utiliza ANGLE/SwiftShader. No se ha demostrado aceleración 3D
por hardware.

La última comprobación del 25/12 encontró Waydroid detenido. Por tanto, no debe
interpretarse como un nuevo arranque funcional ejecutado en ese mismo momento.

### 8.7 Resultado de reducción

| Métrica | Resultado |
|---|---:|
| system.img | 1.802.240.000 bytes |
| vendor.img | 402.653.184 bytes |
| Total combinado | 2.204.893.184 bytes |
| Total anterior de referencia | 2.390.106.112 bytes |
| Reducción | 185.212.928 bytes |
| Porcentaje de reducción | Aproximadamente 7,75 % |
| Exceso sobre 2.000.000.000 bytes | 204.893.184 bytes |
| Exceso sobre 2 GiB | 57.409.536 bytes |

El requisito académico de 2 GB continúa sin poder declararse cumplido. Se debe
aclarar con el docente si se refiere a las imágenes Android, al espacio
instalado, a una distribución comprimida o a otra métrica.

### 8.8 Decisión técnica

Se cierra la etapa de poda de imágenes. No se realizarán más eliminaciones ni
reconstrucciones de system/vendor por ahora. El ahorro adicional no justifica
el riesgo de afectar la compatibilidad gráfica.

No incorporar imágenes binarias al repositorio Git ordinario. Se versionan
los datos de inventario, hashes, tamaños, manifiesto de cambios y resultados
de integridad.

### 8.9 Estado de los siguientes hitos

1. Repetir arranque funcional y persistencia de Binder tras reinicio.
2. Aclarar el requisito académico de 2 GB y el alcance de Ashmem.
3. Verificar zRAM en ejecución.
4. Estudiar y comprobar lmkd.
5. Inspeccionar cgroups efectivos de Waydroid.
6. Comprobar Seccomp-BPF y AppArmor.
7. Medir CPU y RAM en reposo y carga controlada.
8. Preparar pruebas de estrés con límites y salvaguardas.
9. Completar evidencias e informe técnico.
