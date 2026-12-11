# Android-SystemBox

Proyecto integrador de Sistemas Operativos enfocado en diseñar, configurar y
evaluar un entorno Linux x86_64 capaz de ejecutar Android mediante Waydroid,
analizando su aislamiento, seguridad y administración de recursos.

## 1. Propósito

El proyecto busca levantar y documentar un entorno Android sobre Linux para
explorar cómo interactúan el kernel, la comunicación entre procesos, la capa
gráfica, el aislamiento y el manejo de recursos.

En este proyecto se prioriza la observabilidad, la verificabilidad y la
reproducibilidad. Que un componente esté instalado o arranque no significa que
esté listo: cada componente debe contar con pruebas y evidencias que respalden
su funcionamiento.

## 2. Arquitectura del entorno

El entorno de desarrollo se divide en estas capas:

1. Equipo físico con Windows.
2. Virtualización con Oracle VirtualBox.
3. Debian 13 como sistema invitado.
4. Kernel Linux x86_64.
5. Wayland como capa de integración gráfica.
6. Waydroid como entorno de ejecución de Android.
7. Android 13 x86_64 como sistema invitado para aplicaciones.

Por las limitaciones de aceleración gráfica al virtualizar, el renderizado que
se ha observado durante el desarrollo usa SwiftShader.

## 3. Componentes técnicos de estudio

- Kernel Linux x86_64.
- Binder IPC.
- Ashmem o un mecanismo compatible que pueda verificarse.
- Wayland.
- Waydroid.
- zRAM.
- cgroups v2.
- lmkd.
- Seccomp-BPF.
- AppArmor.
- Sockets UNIX.
- Observación de procesos y llamadas al sistema.

## 4. Estado general

### Avances registrados

- Repositorio en GitHub creado y sincronizado.
- Máquina virtual con Debian instalada en VirtualBox.
- Entorno gráfico de Debian funcionando.
- Waydroid 1.6.3 arrancado en pruebas.
- Android 13 x86_64 iniciado y con interfaz gráfica visible.
- Renderizado corriendo mediante SwiftShader.

### Pendiente de auditoría o implementación

- Auditoría de procesos y namespaces.
- Verificación funcional de Binder IPC.
- Verificación de Ashmem o alternativa.
- Inspección de cgroups v2.
- Configuración y medición de zRAM.
- Verificación y calibración de lmkd.
- Políticas de Seccomp-BPF y AppArmor.
- Auditoría acotada de syscalls y sockets UNIX.
- Pruebas controladas de presión de memoria.
- Automatización de procedimientos reproducibles.

## 5. Organización del repositorio

- `docs/`: documentación técnica y registros.
- `scripts/`: automatización y procedimientos.
- `config/`: archivos de configuración versionados.
- `tests/`: pruebas.
- `evidence/`: capturas y resultados verificables.
