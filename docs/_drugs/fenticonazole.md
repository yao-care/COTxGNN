---
layout: default
title: Fenticonazole
parent: Solo Predicción del Modelo (L5)
nav_order: 282
evidence_level: L5
indication_count: 4
monitor_inn: "fenticonazole"
predicted_indications: ["trichomonal vulvovaginitis", "postmenopausal atrophic vaginitis", "vulvitis", "herpetic vulvovaginitis"]
last_modified_at: 2026-11-24
description: "Fenticonazole: nueva indicación predicha, Vulvovaginitis tricomonásica (trichomonal vulvovaginitis) (nivel de evidencia L5). Indicación original: COMBINACIONES DE IMIDAZOL DERIVADOS"
---

# Fenticonazole
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **4** 
{: .fs-6 .fw-300 }

---

## Índice
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## Informe de evaluación farmacéutica

</div>

## Fenticonazole: Vulvovaginitis tricomonásica (trichomonal vulvovaginitis)
{: .text-alpha }

## Resumen en Una Frase

Fenticonazol es un antifúngico derivado del imidazol, de uso tópico vaginal.
El modelo TxGNN predice que podría ser efectivo para **vulvovaginitis tricomonásica (trichomonal vulvovaginitis)**, pero hasta ahora no hay ensayos clínicos registrados ni estudios que evalúen directamente esta enfermedad, por lo que la predicción se apoya solo en el modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | COMBINACIONES DE IMIDAZOL DERIVADOS; FENTICONAZOL |
| Nueva Indicación Predicha | Vulvovaginitis tricomonásica (trichomonal vulvovaginitis) |
| Puntaje de Predicción TxGNN | 0.9950 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 3 de 3) |
| Número de Registros Sanitarios | 3 (vigentes: 3) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Los datos compilados para este informe no incluyen el mecanismo de acción detallado. Según la información disponible, fenticonazol es un imidazol antifúngico que inhibe la síntesis de ergosterol (lanosterol 14-alfa-demetilasa) y daña la membrana citoplasmática de los hongos. La literatura revisada añade que también bloquea oxidasas y peroxidasas del citocromo y reduce la secreción de proteasa ácida de *Candida albicans*, además de mostrar cierta acción antibacteriana.

Algunos imidazoles tienen actividad frente a protozoos, de modo que existe un vínculo mecanístico plausible con *Trichomonas vaginalis*. Sin embargo, los estudios disponibles se centran sobre todo en candidiasis vulvovaginal y no muestran datos de eficacia específicos frente a tricomoniasis.

El puntaje alto del modelo probablemente refleja la similitud con otros imidazoles y no evidencia directa. Por ello, la predicción debe tomarse como una hipótesis por verificar.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [18840006](https://pubmed.ncbi.nlm.nih.gov/18840006/) | 2008 | Revisión | Drugs | Revisa el uso tópico de fenticonazol en dermatología y ginecología: amplio espectro antimicótico, mecanismo de acción en tres vías y cierta acción antibacteriana. |
| [15216954](https://pubmed.ncbi.nlm.nih.gov/15216954/) | 2004 | Estudio clínico abierto, multicéntrico | Journal of Chemotherapy | Óvulos de 1 g de fenticonazol en régimen de 2 días en 101 mujeres con infecciones vaginales simples o mixtas, entre ellas por *Trichomonas vaginalis*; es la única referencia que menciona este microorganismo, pero no se dispone de datos de eficacia específicos para tricomoniasis. |

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19961513 | LOMEXIN CREMA VAGINAL 2% | CREMA VAGINAL | COMBINACIONES DE IMIDAZOL DERIVADOS | Vigente |
| 19963225 | LOMEXIN 600 MG OVULOS | OVULO | FENTICONAZOL | Vigente |
| 20067502 | GITIZOL (FENTICONAZOL 0.02 G/G) CREMA VAGINAL | CREMA VAGINAL | FENTICONAZOL | Vigente |

Se muestran los 3 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-fenticonazole-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Fenticonazole los datos contienen 3 registro(s): 3 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | CREMA VAGINAL | 2 |
| Forma farmacéutica | OVULO | 1 |
| Titular del registro | RECORDATI IRELAND LIMITED | 2 |
| Titular del registro | EUROFARMA COLOMBIA S.A.S. | 1 |
| Descripción ATC | FENTICONAZOL | 2 |
| Descripción ATC | COMBINACIONES DE IMIDAZOL DERIVADOS | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 3 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-fenticonazole-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No hay ensayos clínicos ni estudios que evalúen directamente la vulvovaginitis tricomonásica; la predicción se apoya únicamente en el puntaje del modelo (0.9950) y en una similitud de clase con otros imidazoles. Por eso el nivel de evidencia es L5.

**Para avanzar se necesita:**
- Estudios in vitro de actividad de fenticonazol frente a *Trichomonas vaginalis*.
- Ensayos clínicos que evalúen directamente esta indicación, comparados con el tratamiento estándar.
- Datos detallados del mecanismo de acción y del prospecto (advertencias y contraindicaciones).
- Revisión de seguridad y de interacciones farmacológicas con la información oficial del prospecto.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 3 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

