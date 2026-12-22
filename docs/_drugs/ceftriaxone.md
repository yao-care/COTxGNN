---
layout: default
title: Ceftriaxone
parent: Solo Predicción del Modelo (L5)
nav_order: 144
evidence_level: L5
indication_count: 5
monitor_inn: "Ceftriaxone"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "blood group incompatibility", "chronic otitis media"]
last_modified_at: 2026-11-25
description: "Ceftriaxone: nueva indicación predicha, hiperamilasemia (hyperamylasemia) (nivel de evidencia L5). Indicación original: CEFTRIAXONA"
---

# Ceftriaxone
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

## Ceftriaxone: hiperamilasemia (hyperamylasemia)
{: .text-alpha }

## Resumen en Una Frase

Ceftriaxona es un antibiótico betalactámico que inhibe la síntesis de la pared celular bacteriana.
El modelo TxGNN predice que podría ser útil para **hiperamilasemia (hyperamylasemia)**, pero no hay ensayos clínicos y solo se dispone de **3 publicaciones** con relación indirecta, por lo que la predicción se apoya sobre todo en el puntaje del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | CEFTRIAXONA |
| Nueva Indicación Predicha | hiperamilasemia (hyperamylasemia) |
| Puntaje de Predicción TxGNN | 0.9939 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 6 de 11) |
| Número de Registros Sanitarios | 11 (vigentes: 6) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Ceftriaxone (traducción no oficial): «La ceftriaxona es un fármaco antibacteriano. […] La ceftriaxona es un agente bactericida que actúa mediante la inhibición de la síntesis de la pared celular bacteriana. La ceftriaxona tiene actividad en presencia de algunas betalactamasas, tanto penicilinasas como cefalosporinasas, de bacterias gramnegativas y grampositivas.» Texto original en inglés: "Ceftriaxone is an antibacterial drug. […] Ceftriaxone is a bactericidal agent that acts by inhibition of bacterial cell wall synthesis. Ceftriaxone has activity in the presence of some beta-lactamases, both penicillinases and cephalosporinases, of Gram-negative and Gram-positive bacteria." ([DailyMed: Ceftriaxone And Dextrose (ceftriaxone) prescribing information, B. Braun Medical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=67153914-16bc-490d-82d7-638061618467), versión del 2022-01-13; consultado el 2026-11-19). Por su clase, la ceftriaxona actúa sobre la pared celular de las bacterias y se usa contra infecciones bacterianas.

La hiperamilasemia es un hallazgo de laboratorio (elevación de la amilasa en sangre) y no una enfermedad infecciosa que un antibiótico trate directamente. No se identifica un mecanismo directo plausible entre la ceftriaxona y esta condición.

El único vínculo es indirecto: la ceftriaxona se ha usado de forma profiláctica tras procedimientos endoscópicos de la vía biliar (papilosfinterotomía), que pueden causar elevaciones transitorias de amilasa. El puntaje alto probablemente es un artefacto de la red del modelo y no refleja un beneficio terapéutico demostrado.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [10458061](https://pubmed.ncbi.nlm.nih.gov/10458061/) | 1999 | Estudio clínico | Bratislavske lekarske listy | 30 pacientes tras papilosfinterotomía endoscópica recibieron 1 g de ceftriaxona preventiva frente a 30 sin antibiótico; las bacterias biliares (Pseudomonas aeruginosa, E. coli) fueron sensibles a ceftriaxona. |
| [7522351](https://pubmed.ncbi.nlm.nih.gov/7522351/) | 1994 | Cohorte | Southern Medical Journal | En 38 pacientes con hemorragia intracraneal, muchos presentaron lipasa y amilasa elevadas sin pancreatitis; no evalúa ceftriaxona. |
| [36263834](https://pubmed.ncbi.nlm.nih.gov/36263834/) | 2023 | Reporte de caso | Revista Española de Enfermedades Digestivas | Síndrome de Weil con hemorragia digestiva alta; no demuestra eficacia de ceftriaxona en hiperamilasemia. |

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

<!-- review:begin co-lic-20261124b-ceftriaxone-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "La información de registros puede ser parcial." Eliminado: advertía que la lista de registros podría ser parcial. La tabla de Información de Mercado en Colombia se genera a partir de los datos del INVIMA (Código Único de Medicamentos, datos al 2026-11-23) e indica cuántos registros muestra del total. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261124b-ceftriaxone-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas** (100 interacciones registradas; principales):
  - Gravedad mayor: cloruro de calcio, gluheptonato de calcio y gluconato de calcio.
  - Gravedad moderada: kanamicina, neomicina, estreptomicina y ácido picosulfúrico.
  - Otras con gravedad no clasificada: calcitriol, epinefrina, anfotericina B, manitol, ácido acetilsalicílico, amoxicilina, entre otras.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existen ensayos clínicos ni estudios que evalúen directamente la ceftriaxona en hiperamilasemia, y no hay un mecanismo plausible; la predicción se sostiene solo en el puntaje del modelo (nivel L5).

**Para avanzar se necesita:**
- Datos del mecanismo de acción y de advertencias y contraindicaciones del prospecto.
- Estudios que evalúen directamente la hiperamilasemia como objetivo terapéutico, si se desea reconsiderar la hipótesis.
- Revisión de la seguridad de la ceftriaxona en pacientes con enfermedad hepática o biliar y de las interacciones con soluciones que contienen calcio.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Ceftriaxone And Dextrose (ceftriaxone) prescribing information, B. Braun Medical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=67153914-16bc-490d-82d7-638061618467) |
| 2026-11-24 | Eliminado: "La información de registros puede ser parcial." | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-22 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Ya no aparece tras regenerar el informe (2026-12-22: Informe regenerado el 2026-12-22; la frase original ya no figura en la página.; antes: Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente) | [DailyMed: Ceftriaxone And Dextrose (ceftriaxone) prescribing information, B. Braun Medical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=67153914-16bc-490d-82d7-638061618467) |
| 2026-12-22 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Ya no aparece tras regenerar el informe (2026-12-22: Informe regenerado el 2026-12-22; la frase original ya no figura en la página.; antes: Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente) | [DailyMed: Ceftriaxone And Dextrose (ceftriaxone) prescribing information, B. Braun Medical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=67153914-16bc-490d-82d7-638061618467) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

