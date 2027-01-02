# Cómo crear un caso

Cada caso es un archivo en `casos/fuente/`, por ejemplo `muerte_de_juan.py`, con un diccionario `CASO`.
Usá como modelo `jaque_en_el_alfil.py` (tiene spoilers).

| Campo | Qué es |
|---|---|
| `id` | Único, en minúsculas y con guiones: `muerte-de-juan` |
| `titulo`, `autor` | Nombre del caso y quién lo escribió |
| `tema` | `real`, `medieval`, `cyberpunk` o `poderes` (si falta, `real`) |
| `estilo` | Opcional: cómo hablan los personajes |
| `dificultad` | `bebe`, `facil`, `media`, `dificil`, `extrema` o `L` |
| `intro` | Lo que lee el jugador al empezar |
| `mundo` | Lo que saben todos los personajes (sin la solución) |
| `escena` | Lista de `{id, nombre, texto}` |
| `pericias` | Igual, más `espera`: preguntas que tarda en llegar; opcional `requiere`: ids que hay que tener para que aparezca; opcional `pista`: `{escena: [ids], palabras: [raíces sin tildes]}`, la pericia se descubre al ver eso o al nombrarse en un interrogatorio. Sin `pista`, se ve desde el principio |
| `sospechosos` | `{id, nombre, rol, ficha, secreto, actitud, reacciones}` |
| `solucion` | `{culpable, motivo, motivos, claves, relato}` |

Los sospechosos también pueden tener `pista` (pruebas o palabras que los revelan) y `porque` (la razón que se le muestra al jugador). Sin `pista` aparecen desde el principio.

`secreto` es lo único que ese personaje sabe. `reacciones` indica cómo actúa ante una prueba (`id de prueba: indicación`).
`motivo` es la posición del correcto en `motivos`, empezando en 0.

## Casos con poderes ocultos

Agregá `laboratorio`: `{intro, factores: [{id, nombre, opciones}], intentos, conocido, exito, fallo}` y en `solucion` una `regla`: un número por factor (la opción que se necesita, o `-1` si no importa). Ver `el_reloj_de_ambar.py`.

## Pistas que brillan (`chispas`)

Con `"chispas": True`, nada se abre solo. En `intro` y en los textos de pruebas se marca cada pista así: `{{texto visible|p:pericia,s:sospechoso,m:0}}` (`m:` es la posición del móvil). `menciones` hace lo mismo con las respuestas de los sospechosos: `["julian|parrilla", ["s:julian", "p:cuenta"]]`, en minúsculas y sin tildes. Las pericias y sospechosos ocultos llevan `"pista": {"escena": [], "palabras": []}`. Con `x` como destino la pista es falsa. En `extrema` y `L` las marcas no brillan: el jugador toca la palabra. Todo tiene que poder abrirse solo con los textos (`construir.py` lo comprueba); `menciones` es un camino extra. Ver `jaque_en_el_alfil.py`.

## Móvil en nivel L

En los casos `L` no se muestra la lista de móviles: el jugador lo escribe y la IA lo compara con `motivos[motivo]` y `relato`. Por eso el móvil correcto tiene que estar escrito claro y completo.

## Publicarlo

Subí el archivo a `casos/fuente/` (o mandá un pull request). GitHub ejecuta `construir.py`, que revisa el caso y lo agrega al catálogo. A mano: `python construir.py`.

## Para que sea un buen caso

- La solución tiene que deducirse de pruebas fijas, no depender de que un personaje confiese.
- Cada sospechoso debería ocultar algo, aunque sea inocente.
- Cuanto más difícil: más pistas falsas, más coartadas cubiertas y pruebas que solo sirven combinadas.
