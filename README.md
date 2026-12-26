# Android-SystemBox

Proyecto integrador de Sistemas Operativos enfocado en diseñar, configurar y
evaluar un entorno Linux x86_64 capaz de ejecutar Android mediante Waydroid,
analizando su aislamiento, seguridad y administración de recursos.

## 1. Propósito

El proyecto estudia la ejecución de Android sobre Linux y la interacción entre
el kernel, la comunicación entre procesos, la capa gráfica, el aislamiento y
la gestión de recursos.

Se priorizan la observabilidad, la verificabilidad y la reproducibilidad.
La presencia de un componente no implica que su funcionamiento o cumplimiento
académico estén demostrados: cada requisito debe respaldarse con evidencias.

## 2. Arquitectura del entorno

1. Equipo físico con Windows.
2. Oracle VirtualBox.
3. Debian 13.8 x86_64 como sistema invitado.
4. Kernel Linux del sistema Debian, compartido con los contenedores.
5. Wayland como integración gráfica.
6. Waydroid/LXC como entorno de ejecución Android.
7. Android 13 x86_64.

La ruta gráfica probada utiliza ANGLE/SwiftShader. No se ha demostrado
aceleración 3D por hardware.

## 3. Componentes técnicos

- Kernel Linux x86_64.
- Binder IPC.
- Memoria compartida mediante memfd y revisión de Ashmem.
- Wayland y Waydroid.
- zRAM y lmkd.
- cgroups v2.
- Namespaces.
- Seccomp-BPF y AppArmor.
- Sockets UNIX.
- Observación de procesos y llamadas al sistema.

## 4. Estado del proyecto

### Avances

- Debian 13.8 instalado en VirtualBox.
- Waydroid con Android 13 x86_64.
- Arranque funcional de Android comprobado en pruebas anteriores.
- Binder y sus nodos binder, hwbinder y vndbinder documentados y verificados
  históricamente.
- memfd habilitado.
- Imágenes experimentales de Android optimizadas y verificadas.
- Configuración de Waydroid apuntando al directorio experimental
  `/var/lib/waydroid/experimentos/images-test`.
- Repositorio GitHub organizado y sincronizado con `origin/main`.

### Pendientes

- Repetir la prueba de persistencia de Binder tras reinicio.
- Aclarar el requisito académico de Ashmem y su relación con memfd.
- Verificar zRAM en ejecución y estudiar lmkd.
- Inspeccionar cgroups y límites efectivos de Waydroid.
- Comprobar Seccomp-BPF y AppArmor.
- Medir CPU y memoria en reposo y bajo carga.
- Ejecutar pruebas de estrés controladas.
- Completar evidencias e informe técnico.

## 5. Optimización de imágenes Android

Se optimizaron las imágenes experimentales `system.img` y `vendor.img`
sin modificar el kernel Debian ni las imágenes originales de referencia.

- `system.img`: 1.802.240.000 bytes.
- `vendor.img`: 402.653.184 bytes.
- Total: 2.204.893.184 bytes.
- Reducción respecto de la referencia: 185.212.928 bytes (7,75 %).

La poda se detuvo por criterio de compatibilidad y seguridad. El conjunto
todavía supera 2.000.000.000 bytes y 2 GiB. El alcance exacto del límite
académico debe aclararse con el docente.

La última comprobación del 25/12/2026 encontró Waydroid detenido. Las pruebas
funcionales satisfactorias corresponden a un arranque anterior de las imágenes
optimizadas.

## 6. Organización del repositorio

- `docs/`: registros de desarrollo.
- `documentacion/`: arquitectura, decisiones técnicas, investigación e informes.
- `fases/`: desarrollo organizado según los hitos del proyecto.
- `configuraciones/`: configuraciones versionadas del entorno.
- `scripts/`: instalación, arranque, configuración, verificación y monitoreo.
- `pruebas/`: pruebas de Binder, memoria, aislamiento y rendimiento.
- `evidencias/`: resultados y evidencias organizados por categoría.

Las imágenes binarias de Waydroid y otros archivos voluminosos no se incorporan
al repositorio Git ordinario. Se documentan sus tamaños, hashes y verificaciones.

## 7. Criterio de evidencia

Los estados se clasifican como implementados, verificados históricamente,
pendientes de verificación o pendientes de implementación. No se considera
suficiente una instalación o una configuración declarada sin una prueba
apropiada.

La documentación cronológica se encuentra en
`docs/desarrollo/registro-de-avances.md`.
