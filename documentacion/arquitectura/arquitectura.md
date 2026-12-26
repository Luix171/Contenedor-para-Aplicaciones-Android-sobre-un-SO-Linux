# Arquitectura de Android-SystemBox

## 1. Visión general

Android-SystemBox estudia la ejecución de Android 13 x86_64 sobre Debian 13.8
x86_64 mediante Waydroid/LXC.

La arquitectura se organiza por capas para analizar las dependencias del
kernel, la comunicación entre procesos, la integración gráfica, el aislamiento
y la administración de recursos.

Este documento distingue entre componentes instalados, pruebas históricas y
funcionamiento pendiente de verificación. No implica que todos los requisitos
académicos estén cumplidos.

## 2. Capas del sistema

### 2.1 Equipo físico y virtualización

El equipo físico ejecuta Windows. Oracle VirtualBox proporciona la máquina
virtual donde se ejecuta Debian.

### 2.2 Sistema Linux invitado

- Distribución registrada: Debian 13.8.
- Arquitectura: x86_64.
- Kernel registrado en el entorno: familia 6.12.
- El contenedor comparte el kernel Linux anfitrión; no ejecuta un kernel
  Android independiente.

No se ha documentado la compilación de un kernel propio.

### 2.3 Entorno Android

Waydroid proporciona el entorno de ejecución Android mediante contenedorización
sobre Linux.

- Waydroid: versión 1.6.3 registrada.
- Android: versión 13 x86_64.
- La interfaz Android alcanzó `sys.boot_completed=1` en pruebas funcionales.

### 2.4 Integración gráfica

Wayland integra el escritorio Linux con la interfaz Android.

La ruta gráfica observada utiliza ANGLE/SwiftShader. El funcionamiento visual
está probado, pero no constituye evidencia de aceleración 3D por hardware.

## 3. Componentes y estado consolidado

| Componente | Estado | Evidencia o trabajo pendiente |
|---|---|---|
| Debian 13.8 x86_64 | Implementado | Entorno invitado en VirtualBox |
| Kernel Linux | Implementado | Kernel compartido con Waydroid |
| VirtualBox | Implementado | Registrar recursos asignados vigentes |
| Waydroid 1.6.3 | Implementado | Último estado: Session STOPPED |
| Android 13 x86_64 | Arranque funcional histórico | Repetir arranque tras último cambio |
| Wayland | Funcionamiento observado | Repetir comprobación de periféricos |
| ANGLE/SwiftShader | Funcionamiento observado | No demuestra aceleración hardware |
| Binder IPC | Verificado históricamente | Repetir comprobación tras reinicio |
| memfd | Habilitado | Aclarar alcance académico frente a Ashmem |
| Ashmem | No demostrado | Revisar requisito y mecanismo disponible |
| system.img | Optimizada y activa en configuración | Integridad y hash comprobados |
| vendor.img | Reconstruida y activa en configuración | Integridad y hash comprobados |
| zRAM | Soporte registrado | Falta verificar dispositivo activo y métricas |
| lmkd | Pendiente de auditoría | Verificar servicio, configuración y actividad |
| cgroups v2 | Pendiente de validación efectiva | Inspeccionar jerarquía y límites reales |
| Namespaces | Pendiente de auditoría | Identificar namespaces efectivos |
| Seccomp-BPF | Pendiente | Identificar filtros y realizar pruebas |
| AppArmor | Pendiente | Comprobar estado y políticas aplicadas |
| Sockets UNIX | Pendiente de auditoría | Identificar comunicaciones relevantes |
| Auditoría de syscalls | Pendiente | Definir alcance e instrumentación |
| Pruebas de estrés | Pendiente | Definir límites y salvaguardas |

## 4. Comunicación entre procesos

Binder IPC es un mecanismo central de comunicación de Android.

Se documentaron el módulo y los nodos `binder`, `hwbinder` y `vndbinder`.
La verificación es histórica; debe repetirse después de un reinicio para
comprobar persistencia.

Deben distinguirse tres niveles:

1. Existencia de los dispositivos Binder.
2. Disponibilidad del soporte correspondiente en el kernel.
3. Comunicación funcional entre procesos.

La presencia de nodos por sí sola no demuestra todos los niveles.

## 5. Memoria y recursos

### 5.1 Memoria compartida

Se comprobó el uso de memfd. Esto no permite afirmar automáticamente que se
cumple un requisito que exija Ashmem literal. Se debe aclarar el requisito
académico y documentar la equivalencia o diferencia técnica.

### 5.2 zRAM

El soporte de zRAM está registrado, pero falta demostrar su activación efectiva,
tamaño, algoritmo, prioridad y comportamiento bajo presión de memoria.

### 5.3 lmkd

Está pendiente verificar el servicio, su configuración y su comportamiento
ante presión de memoria.

### 5.4 cgroups

Se debe inspeccionar la jerarquía efectiva de cgroups v2 y comprobar los límites
aplicados a los procesos de Waydroid. La existencia de la jerarquía no demuestra
que existan límites específicos correctamente aplicados.

## 6. Optimización de imágenes Android

La optimización se limitó a las imágenes experimentales de Waydroid bajo
`/var/lib/waydroid/experimentos`. No se modificaron Debian, el kernel anfitrión,
VirtualBox ni las imágenes originales de referencia.

### 6.1 system.img

Se retiraron ocho aplicaciones:

- Gallery2
- Aperture
- DeskClock
- Etar
- Jelly
- Backgrounds
- Recorder
- ExactCalculator

También se retiraron tres XML relacionados con DeskClock y Etar:

- `com.android.deskclock_allowlist.xml`
- `com.android.deskclock_default-permissions.xml`
- `org.lineageos.etar.allowlist.xml`

Tamaño final: 1.802.240.000 bytes.

La comprobación final `e2fsck -fn` no reportó errores y registró 4.804/4.928
archivos y 432.963/440.000 bloques.

La imagen activa `images-test/system.img` coincide con `system-pruned-work.img`.
Se conserva `system.img.pre-pruned` como respaldo.

### 6.2 vendor.img

Se reconstruyó la imagen experimental y se retiraron:

- `libLLVM22.so`
- `libgallium_dri.so`

Tamaño final: 402.653.184 bytes (384 MiB).

Se conservaron los componentes gráficos restantes, incluidos los elementos
identificados como necesarios para mapper/gralloc y `vulkan.pastel`. No se
autoriza continuar retirando controladores Vulkan Radeon o LVP sin una nueva
justificación y pruebas de compatibilidad.

### 6.3 Inventario y resultado

| Imagen | Tamaño | SHA-256 registrado |
|---|---:|---|
| system.img activa | 1.802.240.000 bytes | `d5351b0b4488c1c0c28c276a4b4afef7d52efa75d37106551e5c6232a29415cb` |
| system-pruned-work.img | 1.802.240.000 bytes | `d5351b0b4488c1c0c28c276a4b4afef7d52efa75d37106551e5c6232a29415cb` |
| system.img.pre-pruned | 1.827.717.120 bytes | `30c87ee44412fee4f5017371a6bb6b7c6941d3021853f0adab4a249da8a9455ab` |
| vendor.img activa | 402.653.184 bytes | `608607c71ac235e98299778fc52addece4f19b73e8e4f58a399e1d7b220a6418` |
| vendor-rebuilt.img | 402.653.184 bytes | `608607c71ac235e98299778fc52addece4f19b73e8e4f58a399e1d7b220a6418` |

Los hashes corresponden a las salidas de verificación compartidas el
25/12/2026.

### 6.4 Tamaño combinado y límite académico

- system.img: 1.802.240.000 bytes.
- vendor.img: 402.653.184 bytes.
- Total: 2.204.893.184 bytes.
- Referencia anterior: 2.390.106.112 bytes.
- Reducción: 185.212.928 bytes (aproximadamente 7,75 %).
- Exceso frente a 2.000.000.000 bytes: 204.893.184 bytes.
- Exceso frente a 2 GiB: 57.409.536 bytes.

El significado exacto del límite académico de 2 GB debe aclararse con el
docente. No debe confundirse el tamaño combinado de system/vendor con el
espacio utilizado por Debian, una distribución comprimida o el disco virtual.

Decisión técnica: detener la poda. El ahorro adicional estimado no justifica
el riesgo de afectar la compatibilidad gráfica.

### 6.5 Estado operativo al cierre

La configuración de Waydroid mantiene:

`images_path=/var/lib/waydroid/experimentos/images-test`

`mount_overlays=True`

El 25/12/2026 `waydroid status` informó `Session: STOPPED` y
`Vendor type: MAINLINE`. No se encontraron dispositivos loop ni montajes
relacionados con las imágenes inspeccionadas. `cmp` confirmó que la imagen
system activa coincide con la copia de trabajo.

Las pruebas funcionales anteriores alcanzaron `sys.boot_completed=1` y
comprobaron servicios esenciales de Android. La interfaz fue revisada
satisfactoriamente. Estas pruebas corresponden a un arranque anterior; no se
realizó un nuevo arranque en el momento de la última comprobación.

## 7. Seguridad y aislamiento

Se evaluarán:

- Namespaces de Linux.
- cgroups v2.
- Seccomp-BPF.
- AppArmor.
- Sockets UNIX.
- Permisos y límites del contenedor.

El análisis debe diferenciar configuración declarada, mecanismo disponible y
política realmente aplicada. No se afirmará aislamiento absoluto ni visibilidad
completa sobre todos los procesos y comunicaciones.

## 8. Observabilidad y auditoría

Se utilizarán herramientas del sistema Linux, logs, interfaces del kernel y
pruebas controladas:

- `ps`, `top` y `free`.
- `findmnt` y `lsblk`.
- `systemctl` y `journalctl`.
- `strace`.
- Interfaces de `/proc` y `/sys`.
- Herramientas de inspección de cgroups.

Cada resultado debe indicar fecha, comando, contexto, resultado y limitaciones.

## 9. Próximos hitos

1. Repetir arranque funcional y persistencia de Binder.
2. Aclarar el alcance académico del límite de 2 GB y Ashmem.
3. Verificar zRAM en ejecución.
4. Inspeccionar lmkd y cgroups efectivos.
5. Comprobar Seccomp-BPF y AppArmor.
6. Medir CPU y RAM en reposo y carga controlada.
7. Ejecutar pruebas de estrés con salvaguardas.
8. Completar evidencias e informe técnico.
