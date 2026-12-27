[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español**

# Benchmark de recomendación por IA en Brasil

[![Datos: CC BY 4.0](https://img.shields.io/badge/Datos-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Código: MIT](https://img.shields.io/badge/C%C3%B3digo-MIT-yellow.svg)](LICENSE-CODE) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25694111.svg)](https://doi.org/10.5281/zenodo.25694111) [![validate](https://github.com/LucasFerrazSEO/ai-recommendation-benchmark-brazil/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/ai-recommendation-benchmark-brazil/actions/workflows/validate.yml)

Datos abiertos sobre **lo que responden los asistentes de IA cuando alguien en Brasil pregunta qué empresa contratar**. Cada edición cubre un segmento en una fecha, en ChatGPT, Claude, Gemini, Perplexity y Google AI Mode, y todas usan las mismas columnas.

Los datos muestran cuántas respuestas nombraron una empresa, cuántas empresas distintas aparecieron, cuánto se concentraron las menciones y qué tipos de fuente se citaron. No se nombra a ninguna empresa ni persona.

Creado y mantenido por Lucas Ferraz, especialista en SEO y Generative Engine Optimization en Brasil, con datos bajo CC BY 4.0 y código bajo la licencia MIT. Para citarlo, use el DOI [10.5281/zenodo.25694111](https://doi.org/10.5281/zenodo.25694111), que siempre lleva a la versión más reciente, o **Cite this repository** en GitHub (`CITATION.cff`).

![59 de 160 corredurías de seguros se nombraron una sola vez en 91 respuestas válidas](assets/mentions.es.svg)

## Contenido

- [Resultados por edición](#resultados-por-edición)
- [Cómo leer los números](#cómo-leer-los-números)
- [Resumen](#resumen)
- [Archivos](#archivos)
- [Cómo se midieron las respuestas](#cómo-se-midieron-las-respuestas)
- [Qué se puede comparar](#qué-se-puede-comparar)
- [Limitaciones](#limitaciones)
- [Cómo repetir la medición](#cómo-repetir-la-medición)
- [Próximas ediciones](#próximas-ediciones)
- [Cómo contribuir](#cómo-contribuir)
- [Repositorios relacionados](#repositorios-relacionados)

## Resultados por edición

<!-- summary:start -->
| Segmento | Fecha | Canal | Respuestas válidas | Respuestas que nombran una empresa | Empresas distintas | Menciones | Empresas que suman la mitad de las menciones |
|---|---|---|---|---|---|---|---|
| [Despachos de abogados (piloto)](editions/2026-09-21-law-firms/edition.json) | 2026-09-21 | navegador | 5 de 5 | 5 de 5 | 24 | 29 | n/d |
| [Agencias de GEO](editions/2026-10-01-geo-agencies/edition.json) | 2026-10-01 | navegador | 28 de 30 | 28 de 28 | 41 | 156 | 6 |
| [Corredores de seguros](editions/2026-10-05-insurance-brokers/edition.json) | 2026-10-05 | navegador | 91 de 100 | 87 de 91 | 160 | 470 | 29 |
| [Creación de sitios web](editions/2026-11-13-website-creation/edition.json) | 2026-11-13 | API | 48 de 48 | 44 de 48 | 89 | 201 | 22 |
<!-- summary:end -->

Las ediciones no se midieron de la misma forma, así que la tabla es un índice y no un ranking de segmentos. El piloto de abogados tuvo una ronda por superficie.

## Cómo leer los números

- El 5 de octubre de 2026, 87 de las 91 respuestas válidas nombraron al menos un corredor de seguros, y aparecieron 160 corredores distintos. El más nombrado recibió 26 de las 470 menciones;
- el 1 de octubre de 2026, las 28 respuestas válidas sobre agencias de GEO nombraron 41 agencias, y 6 de ellas sumaron la mitad de las 156 menciones;
- el 13 de noviembre de 2026, 44 de las 48 respuestas nombraron a alguien para crear el sitio. Las 4 respuestas sin nombre vinieron de Claude, en 12 rondas.

Estas frases describen esas respuestas en esas fechas. No explican por qué se nombró a una empresa ni predicen la próxima respuesta.

<!-- surfaces:start -->
### Agencias de GEO, 2026-10-01

| Superficie | Respuestas válidas | Respuestas que nombran una empresa | Empresas distintas | Empresas por respuesta | Empresa más nombrada, parte de las menciones |
|---|---|---|---|---|---|
| ChatGPT | 6 de 6 | 6 de 6 | 7 | 4,7 | 21,4% (6 de 28) |
| Claude | 6 de 6 | 6 de 6 | 16 | 6,3 | 15,8% (6 de 38) |
| Gemini | 4 de 6 | 4 de 4 | 15 | 6,3 | 16,0% (4 de 25) |
| Google AI Mode | 6 de 6 | 6 de 6 | 17 | 5,5 | 12,1% (4 de 33) |
| Perplexity | 6 de 6 | 6 de 6 | 16 | 5,3 | 15,6% (5 de 32) |

### Corredores de seguros, 2026-10-05

| Superficie | Respuestas válidas | Respuestas que nombran una empresa | Empresas distintas | Empresas por respuesta | Empresa más nombrada, parte de las menciones |
|---|---|---|---|---|---|
| ChatGPT | 20 de 20 | 18 de 20 | 45 | 4,8 | 7,4% (7 de 95) |
| Claude | 20 de 20 | 18 de 20 | 49 | 4,4 | 4,6% (4 de 87) |
| Gemini | 11 de 20 | 11 de 11 | 41 | 6,8 | 10,7% (8 de 75) |
| Google AI Mode | 20 de 20 | 20 de 20 | 55 | 5,1 | 10,8% (11 de 102) |
| Perplexity | 20 de 20 | 20 de 20 | 51 | 5,6 | 7,2% (8 de 111) |

### Creación de sitios web, 2026-11-13

| Superficie | Respuestas válidas | Respuestas que nombran una empresa | Empresas distintas | Empresas por respuesta | Empresa más nombrada, parte de las menciones |
|---|---|---|---|---|---|
| ChatGPT | 12 de 12 | 12 de 12 | 17 | 2,5 | 10,0% (3 de 30) |
| Claude | 12 de 12 | 8 de 12 | 43 | 5,3 | 4,7% (3 de 64) |
| Gemini | 12 de 12 | 12 de 12 | 38 | 5,8 | 5,8% (4 de 69) |
| Perplexity | 12 de 12 | 12 de 12 | 23 | 3,2 | 7,9% (3 de 38) |
<!-- surfaces:end -->

Una participación calculada sobre pocas respuestas cambia mucho con una ronda más. Lea el porcentaje junto con el conteo entre paréntesis.

## Resumen

| | |
|---|---|
| Qué es | Conjunto de datos sobre recomendaciones de IA en Brasil, por segmento y fecha, en un formato único |
| Para quién es | Investigadores, periodistas, profesionales de SEO y GEO y empresas que buscan una referencia con conteo y fecha |
| Qué problema resuelve | Estudios de recomendación por IA con columnas distintas, sin el número de rondas o sin Brasil |
| Qué incluye | 4 ediciones, 183 rondas, 172 respuestas válidas, CSV y JSON, diccionario, JSON Schema, validador y pruebas |
| Requisitos | Ninguno para usar los datos. Python 3.9 o posterior para los scripts, sin otros paquetes |
| Idiomas | Preguntas hechas en portugués de Brasil. Documentación en inglés, portugués y español |
| Limitaciones | Pocas rondas por edición y una muestra que no representa al país. Vea [Limitaciones](#limitaciones) |
| Licencia | Datos CC BY 4.0, código MIT |
| Autor | Lucas Ferraz |

## Archivos

| Archivo | Contenido |
|---|---|
| [`data/benchmark.csv`](data/benchmark.csv) | Todas las ediciones, con una fila del total, una por superficie y una por ciudad |
| [`data/benchmark.json`](data/benchmark.json) | Las mismas filas, más las preguntas, las superficies y las limitaciones de cada edición |
| [`data/dictionary.csv`](data/dictionary.csv) | Significado de cada columna y del campo vacío, en inglés |
| [`editions/`](editions) | Conteos brutos y método de cada edición |
| [`schema/edition.schema.json`](schema/edition.schema.json) | JSON Schema de `edition.json` |
| [`docs/verification.md`](docs/verification.md) | Cómo se comprobó cada número con su origen, en inglés |
| [`checksums.sha256`](checksums.sha256) | SHA-256 de los archivos de datos |

Para leer solo el total de cada edición con Python:

```python
import csv

with open("data/benchmark.csv", encoding="utf-8", newline="") as file:
    for row in csv.DictReader(file):
        if row["breakdown"] == "edition":
            print(row["segment"], row["date_end"], row["runs_valid"], row["distinct_companies"])
```

Un campo vacío significa que el dato no se midió. Nunca significa cero.

## Cómo se midieron las respuestas

1. Preguntas fijas, en la voz de un cliente y sin ninguna marca, se hacen en una conversación nueva en cada ronda;
2. un texto fijo pide al asistente que ignore la memoria y la personalización, excepto en Google AI Mode;
3. una empresa cuenta una vez por respuesta, cuando la respuesta la ofrece como opción de contratación. En la edición de creación de sitios no cuentan los marketplaces, los constructores de sitios ni los nombres citados solo como fuente. En la edición de seguros, los corredores digitales cuentan;
4. los rechazos y las respuestas incompletas salen del denominador y quedan en `runs_invalid`;
5. los tipos de fuente vienen de los dominios registrados en cada respuesta, con la lista pública del [estudio sobre las fuentes que citan las IA](https://github.com/LucasFerrazSEO/seo-geo-studies/blob/main/studies/2026-11-sources-ai-cites/README.es.md).

Las preguntas exactas, el canal, el modelo cuando se conoce y la sesión de cada superficie están en `edition.json`.

## Qué se puede comparar

La columna `comparability_group` se construye con canal, superficies, modelos, rondas, tipo de pregunta, lugares y regla de conteo. **Dos ediciones solo se pueden comparar cuando el grupo es el mismo.** Ningún par de las ediciones actuales cumple esta regla.

Dentro de una edición, las superficies se pueden leer lado a lado cuando `comparable_within_edition` es `yes`. En el piloto de abogados el valor es `no`, porque las superficies recibieron preguntas distintas.

## Limitaciones

- **Pocas rondas.** La edición más grande tiene 100, y algunas superficies tienen menos de 12 respuestas válidas;
- **las respuestas varían.** La misma pregunta puede traer otras empresas minutos después;
- **la muestra no es representativa.** El autor eligió las preguntas, las ciudades y los segmentos, y nada aquí describe a todo Brasil;
- **un día por edición.** Todavía no hay una tendencia para leer;
- **el autor trabaja en este campo.** Lucas Ferraz SEO, la agencia del autor, compite en dos de los cuatro segmentos. Queda fuera de los conteos, y cada edición informa cuántas veces ocurrió;
- **modelo no registrado en el navegador.** Tres ediciones no traen el nombre del modelo, porque no se anotó durante la medición;
- **la API no es la aplicación.** La edición de creación de sitios usó API, y sus respuestas pueden ser distintas de las que ven las personas.

Ningún número de aquí sirve para prometer que una IA recomendará a una empresa.

## Cómo repetir la medición

1. Copie las preguntas de una edición o elija otras en [prompts-visibilidade-ia](https://github.com/LucasFerrazSEO/prompts-visibilidade-ia);
2. siga el [geo-measurement-protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol) para la sesión, las rondas y los rechazos;
3. guarde las respuestas completas y clasifíquelas una por una;
4. complete las [plantillas](templates) y ejecute el validador:

```bash
python scripts/validate.py editions/2026-10-05-insurance-brokers
python scripts/build.py
python -m unittest discover -s tests
```

## Próximas ediciones

El plan es un segmento a la vez: una nueva medición de despachos de abogados con el diseño completo y, después, dentistas, médicos, fisioterapeutas, contadores y nutricionistas. Una edición entra solo después de medida y comprobada, por eso no hay una fecha prometida.

## Cómo contribuir

Puede enviar una nueva edición de un segmento o un segmento que todavía no está aquí. [CONTRIBUTING.md](CONTRIBUTING.md), en inglés, explica las reglas, que incluyen declarar conflictos de interés y no enviar nunca nombres de empresas.

## Repositorios relacionados

- [seo-geo-studies](https://github.com/LucasFerrazSEO/seo-geo-studies/blob/main/README.es.md): los estudios completos, con DOI, detrás de tres de las cuatro ediciones;
- [geo-measurement-protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol/blob/main/README.es.md): cómo medir recomendación y citación por IA;
- [prompts-visibilidade-ia](https://github.com/LucasFerrazSEO/prompts-visibilidade-ia/blob/main/README.es.md): preguntas fijas por segmento;
- [seo-geo-skills](https://github.com/LucasFerrazSEO/seo-geo-skills/blob/main/README.es.md): skills de SEO y GEO para Claude Code, una de ellas para registrar rondas de visibilidad en IA.

## Autor

[Lucas Ferraz](https://lucasferraz.com) es especialista en SEO, creación de sitios web y Generative Engine Optimization y fundador de [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## Licencia

Datos y documentación bajo [CC BY 4.0](LICENSE). Código (`scripts/`, `tests/` y el JSON Schema) bajo la [licencia MIT](LICENSE-CODE).
