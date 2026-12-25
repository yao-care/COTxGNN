---
layout: default
title: Diatrizoate
parent: Solo Predicción del Modelo (L5)
nav_order: 216
evidence_level: L5
indication_count: 1
monitor_inn: "diatrizoate"
predicted_indications: ["rheumatoid arthritis"]
last_modified_at: 2026-11-24
description: "Diatrizoate: nueva indicación predicha, Artritis reumatoide (nivel de evidencia L5). Indicación original: Combinaciones de medios de contraste para rayos X de alta osmolaridad"
---

# Diatrizoate
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **1** 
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

## Diatrizoato: De Medio de Contraste Radiológico a Artritis Reumatoide
{: .text-alpha }

## Resumen en Una Frase

Diatrizoato es un medio de contraste yodado de alta osmolaridad para rayos X, utilizado originalmente como ayuda en estudios radiográficos.
El modelo TxGNN predice que podría ser efectivo para **artritis reumatoide**, pero no hay **ensayos clínicos** y solo existe **1 publicación**, que describe un método de laboratorio y no un uso terapéutico del fármaco.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Combinaciones de medios de contraste para rayos X de alta osmolaridad |
| Nueva Indicación Predicha | Artritis reumatoide |
| Puntaje de Predicción TxGNN | 0.9902 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción. Según la información conocida, el diatrizoato es un medio de contraste yodado de alta osmolaridad, cuya utilidad en imagenología radiográfica está establecida. No se le conoce una farmacología antiinflamatoria o inmunomoduladora.

No se identificó un vínculo mecanístico creíble entre la indicación original y la artritis reumatoide. El puntaje de 0.9902 del modelo TxGNN es solo una predicción computacional y no está respaldado por datos clínicos ni mecanísticos.

La única publicación recuperada (PMID 6491310, 1984) describe el uso de Ficoll-Hypaque, un medio de gradiente de densidad que contiene sales de diatrizoato, para separar células de sangre normal y de pacientes con artritis reumatoide in vitro. Es un método de aislamiento celular, no un uso terapéutico, por lo que la asociación probablemente es un artefacto del uso del reactivo y no evidencia de eficacia.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [6491310](https://pubmed.ncbi.nlm.nih.gov/6491310/) | 1984 | Estudio metodológico in vitro | Journal of Immunological Methods | Reevaluación de la centrifugación en Ficoll-Hypaque y Ficoll-Nycodenz para separar leucocitos de sangre normal y de artritis reumatoide; no evalúa el diatrizoato como tratamiento |

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 34342 | MD- GASTROVIEW® (MEDIO DE CONTRASTE PARA RADIOGRAFIA) | SOLUCION ORAL | COMBINACIONES MEDIOS DE CONTRASTE PARA RAYOS X DE ALTA OSMOLARIDAD | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

<!-- review:begin co-lic-20261124b-diatrizoate-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "La lista puede ser parcial: los datos compilados indican al menos 1 registro sanitario." Eliminado: advertía que la lista de registros podría ser parcial. La tabla de Información de Mercado en Colombia se genera a partir de los datos del INVIMA (Código Único de Medicamentos, datos al 2026-11-23) e indica cuántos registros muestra del total. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261124b-diatrizoate-1 -->

<!-- review:begin co-lf-20261225-diatrizoate-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Diatrizoate los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION ORAL | 1 |
| Titular del registro | LIEBEL - FLARSHEIM COMPANY LLC | 1 |
| Descripción ATC | COMBINACIONES MEDIOS DE CONTRASTE PARA RAYOS X DE ALTA OSMOLARIDAD | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-diatrizoate-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se registraron 156 interacciones. Entre las de nivel mayor figuran metformina, anfotericina B (y sus formulaciones lipídicas y liposomal), mesalazina, balsalazida, olsalazina, sulfasalazina, kanamicina, neomicina, estreptomicina, polimixina B, vancomicina, ketorolaco y aciclovir. Entre las de nivel moderado figuran manitol, acebutolol, acetazolamida y nifedipino.

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo TxGNN. La única publicación es un método de laboratorio que usa un reactivo con diatrizoato, sin estudios que evalúen la enfermedad como objetivo terapéutico. No hay mecanismo plausible ni ensayos clínicos.

**Para avanzar se necesita:**
- Datos del mecanismo de acción del diatrizoato
- Evidencia preclínica o clínica que estudie directamente su efecto en artritis reumatoide
- Advertencias y contraindicaciones del prospecto de INVIMA
- Evaluación de la vía de administración (la presentación local es oral, de uso diagnóstico)

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "La lista puede ser parcial: los datos compilados indican al menos 1 re…" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

