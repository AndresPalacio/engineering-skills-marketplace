# Comprobar una guía de consola

Caso ficticio. El manual de la versión candidata promete que `informes obtener 7 --salida siete.csv` descarga un archivo de la cuenta activa. El cliente ahora ofrece `--destino` y exige elegir un perfil al iniciar una sesión nueva.

| Evidencia inicial | Ensayo que resuelve la duda | Decisión |
| --- | --- | --- |
| La ayuda omite `--salida` | Ejecutar el ejemplo con un perfil de prueba y verificar el archivo | Si el alias sigue admitido y el contenido es correcto, el nombre antiguo por sí solo no rompe el ejemplo. |
| El autor ya tenía un perfil | Repetir desde un directorio de configuración vacío, siguiendo la guía desde la instalación | Si el primer intento termina con «seleccione perfil», documentar el paso previo donde el lector lo necesita. |
| El archivo existe | Usar un destino temporal vacío y datos distintos en dos perfiles con el informe 7 | Si se descarga el informe de otra cuenta, escalar el defecto del cliente. Una edición de la guía no resuelve el problema. |
| El manual estable enlaza `#salida` | Renderizar la página de la versión enlazada y buscar el identificador generado | Conservar el enlace si funciona en su versión. Corregir solo los destinos afectados. |

**Ejemplo de hallazgo.** En «Inicio rápido» de la versión candidata, quien acaba de instalar el cliente llega al paso de descarga sin un perfil activo. La sesión limpia termina antes de crear `siete.csv`. Tras seleccionar el perfil de prueba, el mismo comando produce el contenido esperado. Añadir la selección del perfil antes de la primera descarga y repetir la guía con configuración vacía.
