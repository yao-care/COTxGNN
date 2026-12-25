---
layout: default
title: Etofenamato
parent: Solo Predicción del Modelo (L5)
nav_order: 345
evidence_level: L5
indication_count: 9
drugbank_id: DB08984
monitor_inn: "Etofenamate"
predicted_indications: ["ankylosing spondylitis", "rheumatoid vasculitis", "hypermobility of coccyx", "acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "pseudoachondroplasia", "myosclerosis", "polyarticular juvenile rheumatoid arthritis", "Kummell disease"]
last_modified_at: 2026-12-23
description: "Etofenamato: nueva indicación predicha, Espondilitis anquilosante (ankylosing spondylitis) (nivel de evidencia L5). Indicación original: ETOFENAMATO"
---

# Etofenamato
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **9** 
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

## Etofenamato: Espondilitis anquilosante (ankylosing spondylitis)
{: .text-alpha }

## Resumen en Una Frase

Etofenamato es un antiinflamatorio no esteroideo (AINE) de la familia de los fenamatos, éster del ácido flufenámico, que se presenta principalmente en formas de uso tópico.
El modelo TxGNN predice que podría ser efectivo para **Espondilitis anquilosante (ankylosing spondylitis)**,
pero la evidencia es muy limitada: **0 ensayos clínicos** y **1 publicación**, un estudio farmacocinético que no evalúa eficacia en esta enfermedad.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | ETOFENAMATO |
| Nueva Indicación Predicha | Espondilitis anquilosante (ankylosing spondylitis) |
| Puntaje de Predicción TxGNN | 1.0000 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 5) |
| Número de Registros Sanitarios | 5 (vigentes: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción registrado para este fármaco. Por su clase, etofenamato es un AINE que inhibe la ciclooxigenasa y reduce la inflamación y el dolor mediados por prostaglandinas. Los AINE son el tratamiento sintomático de primera línea de la espondilitis anquilosante, de modo que la lógica a nivel de clase es plausible.

Sin embargo, esa plausibilidad es solo de clase farmacológica. No hay estudios que evalúen etofenamato en espondilitis anquilosante ni en otras formas de espondiloartritis axial. La única publicación disponible muestra que el fármaco alcanza el suero y el líquido sinovial tras iontoforesis, lo que demuestra llegada al tejido pero no eficacia clínica.

Además, la vía de administración es una limitación importante. Una aplicación tópica difícilmente alcanzaría concentraciones eficaces en las articulaciones axiales (columna y sacroilíacas), que son el blanco principal de esta enfermedad. El puntaje alto del modelo debe leerse como una hipótesis de investigación y no como una demostración de eficacia.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [11455681](https://pubmed.ncbi.nlm.nih.gov/11455681/) | 2001 | Estudio farmacocinético | Arzneimittel-Forschung | En 11 pacientes con lumbalgia y 13 con sinovitis de rodilla, el gel de etofenamato aplicado por iontoforesis durante 5 días (100 mg diarios) se midió en suero y líquido sinovial. El estudio documenta penetración tisular, no eficacia clínica, y no incluyó pacientes con espondilitis anquilosante. |

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20069025 | ETOFENAMATO 1G/2ML | SOLUCION INYECTABLE | ETOFENAMATO | Vigente |
| 20089329 | TOFEDOL ®1G/ 2 ML SOLUCION INYECTABLE | SOLUCION INYECTABLE | ETOFENAMATO | Vigente |
| 19923329 | RHEUMON ® FORTE GEL | GEL TOPICO | ETOFENAMATO | Temp. no comerc - Vigente |
| 35987 | RHEUMON® GEL | GEL TOPICO | ETOFENAMATO | Temp. no comerc - Vigente |
| 20164530 | ETOFENAMATO 1G/2ML SOLUCION INYECTABLE | SOLUCION INYECTABLE | ETOFENAMATO | Temp. no comerc - Vigente |

Se muestran los 5 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-etofenamato-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Etofenamato los datos contienen 5 registro(s): 2 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 2 |
| Titular del registro | LABORATORIOS MK S.A.S | 1 |
| Titular del registro | HUMAX PHARMACEUTICAL S.A. | 1 |
| Descripción ATC | ETOFENAMATO | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 2 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-etofenamato-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya en la lógica de clase de los AINE, pero no existe ningún estudio que evalúe etofenamato en espondilitis anquilosante. La única publicación es farmacocinética y la vía tópica limita el acceso a las articulaciones axiales, por lo que el nivel de evidencia es L5.

**Para avanzar se necesita:**
- Datos de mecanismo de acción y de seguridad (advertencias y contraindicaciones) tomados del prospecto aprobado en Colombia.
- Estudios que evalúen si la formulación inyectable o tópica alcanza concentraciones eficaces en articulaciones axiales.
- Estudios preclínicos o clínicos exploratorios de eficacia en espondilitis anquilosante, con comparación frente a los AINE de uso estándar.
- Análisis de la ventaja real de etofenamato frente a los AINE sistémicos ya establecidos para esta enfermedad.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 2 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

