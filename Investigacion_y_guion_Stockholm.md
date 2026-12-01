# Investigación y guion: formato Stockholm

## Investigación breve

### ¿Qué es?

Stockholm es un formato de texto plano para guardar alineamientos múltiples: comparaciones de varias secuencias de ADN, ARN o proteínas organizadas por columnas. Las columnas ayudan a observar posiciones equivalentes; los huecos se indican con `-` o `.`. El formato puede incluir anotaciones que describen el alineamiento, una secuencia completa o una posición específica.

### Estructura básica

- La primera línea identifica la versión: `# STOCKHOLM 1.0`.
- Cada línea de secuencia contiene un nombre y la secuencia ya alineada.
- La última línea del bloque es `//`.
- Las anotaciones son opcionales. Sus prefijos indican a qué nivel se aplican:

| Prefijo | Nivel | Explicación sencilla |
| --- | --- | --- |
| `#=GF` | Archivo/alineamiento | Información general, por ejemplo nombre (`ID`) o descripción (`DE`). |
| `#=GS` | Secuencia | Información de una secuencia, por ejemplo descripción (`DE`) o acceso (`AC`). |
| `#=GC` | Columna | Información compartida por cada posición alineada; cada carácter corresponde a una columna. `SS_cons` puede indicar estructura secundaria consenso de ARN. |
| `#=GR` | Secuencia y columna | Anotación de cada posición de una secuencia concreta; cada carácter corresponde a una columna. |

Los nombres de las etiquetas son claves: el formato organiza la anotación, pero un programa debe conocer una etiqueta concreta para interpretar su significado. Algunas etiquetas comunes se definen por herramientas y bases de datos como HMMER, Infernal, Pfam y Rfam.

### Ejemplo didáctico

```text
# STOCKHOLM 1.0
#=GF ID ejemplo
humano AC-GT
raton  ACTGT
#=GC RF xxxxx
//
```

Este es un ejemplo inventado para explicar la estructura, no un dato biológico. Ambas secuencias tienen cinco columnas. En la tercera columna, `humano` tiene un hueco (`-`) y `raton` tiene `T`. `#=GF ID` da un identificador al alineamiento; `#=GC RF` es una anotación general de columnas. La etiqueta `RF` se usa como línea de referencia en ciertos programas, pero su interpretación depende de la aplicación.

### ¿Para qué se usa y cuáles son sus límites?

El formato permite compartir alineamientos junto con anotaciones útiles. Se usa en herramientas de análisis y en recursos como Pfam (familias de proteínas) y Rfam (familias de ARN). Rfam solicita Stockholm 1.0 para enviar alineamientos semilla y anota en ellos estructura secundaria consenso. Infernal utiliza alineamientos Stockholm con estructura secundaria para construir modelos de covarianza de ARN.

Stockholm almacena la comparación y sus anotaciones; no realiza por sí solo el alineamiento ni garantiza que sea correcto. Tampoco todas las aplicaciones entienden todas las etiquetas. Para leer o validar un archivo hay que seguir lo que espera el programa receptor.

## Guion para exponer (aprox. 5 minutos)

### Diapositiva 1 — Formato Stockholm

Hola. Hoy explicaré qué es el formato Stockholm y por qué se utiliza en bioinformática. La idea principal es sencilla: guarda varias secuencias biológicas alineadas y permite añadir información para entenderlas mejor.

### Diapositiva 2 — ¿Qué es un alineamiento?

Un alineamiento coloca secuencias en filas para comparar sus posiciones. Puede usarse con ADN, ARN o proteínas. Las letras de una misma columna se consideran posiciones comparables, y los guiones o puntos representan huecos introducidos durante el alineamiento. El formato guarda el resultado de esa comparación.

### Diapositiva 3 — ¿Qué es Stockholm?

Stockholm es un formato de texto plano para almacenar alineamientos múltiples. Además de las secuencias, puede guardar anotaciones. Esto es útil porque permite conservar contexto sobre el conjunto, sobre cada secuencia o sobre las posiciones alineadas. No es un programa que haga la comparación: es una manera de guardar los datos.

### Diapositiva 4 — Partes y anotaciones

Un archivo comienza con `# STOCKHOLM 1.0`, luego tiene anotaciones opcionales y las filas de secuencias, y termina con `//`. Hay cuatro prefijos que conviene recordar: GF describe el alineamiento completo; GS describe una secuencia; GC describe columnas compartidas; y GR describe posiciones de una secuencia particular. Las dos últimas suelen tener un carácter por columna.

### Diapositiva 5 — Ejemplo

En este ejemplo inventado, las dos secuencias tienen cinco posiciones alineadas. El guion en `AC-GT` ocupa una columna, así que no debemos quitarlo al comparar. La línea `#=GF ID ejemplo` le da un identificador al alineamiento. Una línea GC puede añadir una marca para cada columna. La información de una línea de anotación depende de su etiqueta y del programa que la lea.

### Diapositiva 6 — ¿Qué significan las anotaciones?

Aquí vemos la diferencia entre los niveles: GF se aplica al archivo; GS a una fila; GC a una columna común; y GR a una fila y sus columnas. Por ejemplo, en alineamientos de ARN se puede guardar una estructura secundaria consenso con una anotación GC llamada `SS_cons`. No hace falta memorizar todas las etiquetas; basta con reconocer el prefijo y saber a qué parte se refiere.

### Diapositiva 7 — Uso y límites

Stockholm se utiliza en herramientas y bases de datos como HMMER, Infernal, Pfam y Rfam. Rfam publica familias de ARN con alineamientos y estructura consenso, e Infernal puede usar esa información para modelar ARN. Pero el archivo no hace el análisis por sí mismo, y un programa puede ignorar etiquetas que no reconoce. Siempre hay que revisar los requisitos de la herramienta que se usará.

### Diapositiva 8 — Cierre y fuentes

En resumen, Stockholm combina tres ideas: un encabezado para identificar el formato, secuencias alineadas en filas y anotaciones opcionales. Su ventaja es conservar datos y contexto en un archivo de texto. Las fuentes principales de esta explicación son la especificación Stockholm 1.0, la guía oficial de Infernal y la documentación de Rfam. Gracias.

## Fuentes consultadas

1. Sonnhammer, E. (s. f.). *Stockholm format, version 1.0: specification*. Especificación del formato: https://sonnhammer.sbc.su.se/Stockholm.html
2. Eddy, S. R. et al. (2023). *Infernal User’s Guide*, sección “Stockholm, the recommended multiple sequence alignment format”. https://eddylab.org/infernal/Userguide.pdf
3. EMBL-EBI, Rfam. *Submit an Alignment*. Requisitos para alineamientos semilla y ejemplo Stockholm: https://rfam.org/submit-alignment
4. scikit-bio. *Stockholm format documentation*. Descripción de estructura y tipos GF/GS/GR/GC: https://scikit.bio/docs/dev/generated/skbio.io.format.stockholm.html

Las fuentes son documentación técnica primaria o de proyectos científicos que usan el formato. El alineamiento del ejemplo es únicamente didáctico.
