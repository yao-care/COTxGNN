---
layout: default
title: Ceftriaxona
parent: Solo Predicción del Modelo (L5)
nav_order: 168
evidence_level: L5
indication_count: 5
drugbank_id: DB01212
monitor_inn: "Ceftriaxone"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "blood group incompatibility", "chronic otitis media"]
last_modified_at: 2026-12-22
description: "Ceftriaxona: nueva indicación predicha, Hiperamilasemia (hyperamylasemia) (nivel de evidencia L5). Indicación original: CEFTRIAXONA"
---

# Ceftriaxona
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **5** 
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

## Ceftriaxona: Hiperamilasemia (hyperamylasemia)
{: .text-alpha }

## Resumen en Una Frase

Ceftriaxona es un antibiótico inyectable con numerosos registros sanitarios vigentes en Colombia.
El modelo TxGNN predice que podría ser efectivo para **Hiperamilasemia (hyperamylasemia)**,
pero actualmente no hay ensayos clínicos registrados y solo **3 publicaciones** aparecen en los datos compilados, ninguna de las cuales estudia directamente el tratamiento de esta condición con ceftriaxona.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | CEFTRIAXONA |
| Nueva Indicación Predicha | Hiperamilasemia (hyperamylasemia) |
| Puntaje de Predicción TxGNN | 0.9939 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 6 de 11) |
| Número de Registros Sanitarios | 11 (vigentes: 6) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Ceftriaxona (traducción no oficial): «La ceftriaxona es un fármaco antibacteriano. […] La ceftriaxona es un agente bactericida que actúa mediante la inhibición de la síntesis de la pared celular bacteriana. La ceftriaxona tiene actividad en presencia de algunas betalactamasas, tanto penicilinasas como cefalosporinasas, de bacterias gramnegativas y grampositivas.» Texto original en inglés: "Ceftriaxone is an antibacterial drug. […] Ceftriaxone is a bactericidal agent that acts by inhibition of bacterial cell wall synthesis. Ceftriaxone has activity in the presence of some beta-lactamases, both penicillinases and cephalosporinases, of Gram-negative and Gram-positive bacteria." ([DailyMed: Ceftriaxone And Dextrose (ceftriaxone) prescribing information, B. Braun Medical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=67153914-16bc-490d-82d7-638061618467), versión del 2022-01-13; consultado el 2026-12-21). Por conocimiento general, ceftriaxona es una cefalosporina de tercera generación que actúa contra bacterias; no existe, con los datos disponibles, un vínculo mecanístico demostrado con la hiperamilasemia.

La hiperamilasemia es una elevación de la amilasa en sangre. Los datos compilados no incluyen un análisis de similitud entre la indicación original y esta nueva indicación, por lo que la predicción debe considerarse una hipótesis del modelo y no una conclusión respaldada por estudios.

Una posible conexión indirecta es el contexto biliar y pancreático: un estudio describe el uso preventivo de ceftriaxona tras papilosfinterotomía endoscópica, procedimiento en el que puede haber elevación de enzimas pancreáticas. Esta relación no está confirmada por los datos y debe verificarse.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [10458061](https://pubmed.ncbi.nlm.nih.gov/10458061/) | 1999 | Estudio comparativo (30 pacientes con ceftriaxona 1 g preventiva vs. 30 sin antibiótico) | Bratislavske lekarske listy | Evalúa el efecto profiláctico de ceftriaxona tras papilosfinterotomía endoscópica; las bacterias biliares halladas (Pseudomonas aeruginosa y E. coli) fueron sensibles a ceftriaxona. No se centra en la hiperamilasemia. |
| [7522351](https://pubmed.ncbi.nlm.nih.gov/7522351/) | 1994 | Estudio clínico | Southern Medical Journal | Describe hiperamilasemia de origen pancreático sin pancreatitis en pacientes con hemorragia intracraneal (38 pacientes). No involucra ceftriaxona. |
| [36263834](https://pubmed.ncbi.nlm.nih.gov/36263834/) | 2023 | Reporte de caso | Revista Española de Enfermedades Digestivas | Síndrome de Weil con hemorragia digestiva alta. No evalúa ceftriaxona para hiperamilasemia. |

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19914040 | AXTAR®1G POLVO ESTERIL PARA INYECCION | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | CEFTRIAXONA | Vigente |
| 19919587 | CEFTRIAXONA PARA INYECCION1000 MG | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | CEFTRIAXONA | Vigente |
| 20028604 | CEFTRIDELT® | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | CEFTRIAXONA | Vigente |
| 20166360 | CEFTRIAXONA 1.0 G POLVO LIOFILIZADO PARA RECONSTITUIR | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | CEFTRIAXONA | Vigente |
| 20208606 | CEFTRIAXONA PARA INYECCIÓN 1 G | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | CEFTRIAXONA | Vigente |

Se muestran 5 de 11 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

El detalle de los registros sanitarios lo incorpora el programa del sitio.

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el modelo: no hay ensayos clínicos y ninguna de las publicaciones identificadas estudia directamente ceftriaxona para tratar la hiperamilasemia, por lo que el nivel de evidencia es L5.

**Para avanzar se necesita:**
- Datos del mecanismo de acción y de un posible vínculo mecanístico con la hiperamilasemia
- Estudios clínicos u observacionales que evalúen directamente ceftriaxona en esta condición
- Información de seguridad del prospecto (advertencias y contraindicaciones) aún no disponible en los datos compilados
- Revisión de si la elevación de amilasa es un efecto adverso o un hallazgo clínico asociado al uso de ceftriaxona, y no un objetivo terapéutico

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Ceftriaxone And Dextrose (ceftriaxone) prescribing information, B. Braun Medical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=67153914-16bc-490d-82d7-638061618467) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Ceftriaxone And Dextrose (ceftriaxone) prescribing information, B. Braun Medical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=67153914-16bc-490d-82d7-638061618467) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

