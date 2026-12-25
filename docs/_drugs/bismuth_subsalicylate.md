---
layout: default
title: Bismuth Subsalicylate
parent: Solo Predicción del Modelo (L5)
nav_order: 109
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-25
description: "Bismuth Subsalicylate: nueva indicación predicha, Paratifoidea (fiebre paratifoidea) (nivel de evidencia L5). Indicación original: Subcitrato de bismuto / Subsalicilato de bismuto"
monitor_inn: "Bismuth subsalicylate"
predicted_indications: ["paratyphoid fever", "diffuse scleroderma", "salmonellosis", "typhoid fever", "conjunctivitis", "relapsing fever", "acute contagious conjunctivitis", "gingivitis", "punctate epithelial keratoconjunctivitis", "otitis externa"]
---

# Bismuth Subsalicylate
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **10** 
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

## Subsalicilato de Bismuto: De Trastornos Gastrointestinales a Paratifoidea
{: .text-alpha }

## Resumen en Una Frase

El subsalicilato de bismuto está registrado en Colombia como producto de bismuto de uso oral (suspensión y tableta masticable), y se emplea clásicamente en trastornos digestivos.
El modelo TxGNN predice que podría ser efectivo para **paratifoidea (fiebre paratifoidea)**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta indicación específica; se trata solo de una predicción del modelo.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Subcitrato de bismuto / Subsalicilato de bismuto (según el texto del registro INVIMA) |
| Nueva Indicación Predicha | Paratifoidea (fiebre paratifoidea) |
| Puntaje de Predicción TxGNN | 0.9998 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 6 de 6) |
| Número de Registros Sanitarios | 6 (vigentes: 6) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Bismuth Subsalicylate es (traducción no oficial): «Inhibidor de la ciclooxigenasa». Texto original en inglés: "Cyclooxygenase inhibitor" ([ChEMBL CHEMBL1120 (bismuth subsalicylate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1120), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, el subsalicilato de bismuto es una sal de bismuto poco soluble en agua, usada para trastornos gastrointestinales, con actividad antisecretora y antibacteriana frente a patógenos entéricos. Mecanísticamente, esto podría relacionarse con infecciones entéricas por *Salmonella*.

La paratifoidea es una infección sistémica por *Salmonella*. Un agente de acción local en el intestino difícilmente sería suficiente, ya que el tratamiento requiere antibióticos sistémicos. El alto puntaje del modelo no está respaldado por evidencia en los datos compilados y debe interpretarse con cautela.

### Otras predicciones del modelo (para contexto)

| Posición | Enfermedad | Puntaje TxGNN | Nivel de Evidencia | Recomendación |
|------|------|------|------|------|
| 2 | Esclerodermia difusa | 0.9996 | L5 | Hold |
| 3 | Salmonelosis | 0.9995 | L5 | Pregunta de investigación |
| 4 | Fiebre tifoidea | 0.9992 | L5 | Hold |
| 5 | Conjuntivitis | 0.9992 | L5 | Hold |
| 6 | Fiebre recurrente | 0.9985 | L5 | Hold |
| 7 | Conjuntivitis contagiosa aguda | 0.9984 | L5 | Hold |
| 8 | Gingivitis | 0.9975 | L5 | Pregunta de investigación |
| 9 | Queratoconjuntivitis epitelial punteada | 0.9974 | L5 | Hold |
| 10 | Otitis externa | 0.9968 | L5 | Hold |

Las predicciones con algo de respaldo indirecto son la **salmonelosis** (estudio in vitro que muestra que el subsalicilato de bismuto se une a bacterias y las mata) y la **gingivitis** (estudios preclínicos con nanopartículas y membranas dentales). La esclerodermia difusa carece de un fundamento mecanístico claro; su puntuación proviene del modelo TxGNN (aprendizaje profundo) y probablemente refleje similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para paratifoidea.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para paratifoidea.

Como referencia, la literatura disponible para la predicción cercana de **salmonelosis** es la siguiente:

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [2694949](https://pubmed.ncbi.nlm.nih.gov/2694949/) | 1989 | Estudio in vitro | Antimicrob Agents Chemother | El subsalicilato de bismuto se une a bacterias de diversas especies y las mata; reducción de 4 log10 de *E. coli* en 4 horas |
| [3893119](https://pubmed.ncbi.nlm.nih.gov/3893119/) | 1985 | Revisión | Am J Med | Como agente antisecretor, reduce el número de deposiciones en cerca de 50% en diarrea aguda |
| [2655632](https://pubmed.ncbi.nlm.nih.gov/2655632/) | 1989 | Revisión | Annu Rev Public Health | Control de enfermedades diarreicas (evidencia indirecta) |
| [1760758](https://pubmed.ncbi.nlm.nih.gov/1760758/) | 1991 | Revisión veterinaria | Vet Clin North Am Food Anim Pract | Manejo de diarrea en terneros neonatos; menciona antisecretores como el subsalicilato de bismuto |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 1991423 | BISBACTER® SUSPENSION | SUSPENSION ORAL | BISMUTO SUBCITRATO | Vigente |
| 20172297 | BISLAKSO ® | SUSPENSION ORAL | SUBSALICILATO DE BISMUTO | Vigente |
| 20198307 | BISMUCAR® | SUSPENSION ORAL | SUBSALICILATO DE BISMUTO | Vigente |
| 20248335 | BISMUCAR® TABLETAS | TABLETA MASTICABLE | SUBSALICILATO DE BISMUTO | Vigente |
| 42932 | BISBACTER® TABLETAS | TABLETA MASTICABLE | BISMUTO SUBCITRATO | Vigente |

Se muestran 5 de 6 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-bismuth_subsalicylate-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Bismuth Subsalicylate los datos contienen 6 registro(s): 6 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SUSPENSION ORAL | 4 |
| Forma farmacéutica | TABLETA MASTICABLE | 2 |
| Titular del registro | EUROFARMA COLOMBIA S.A.S. | 2 |
| Titular del registro | LABORATORIO FRANCO COLOMBIANO - LAFRANCOL S.A.S. | 1 |
| Titular del registro | NASHEL SAS | 1 |
| Titular del registro | LABORATORIO FRANCO COLOMBIANO LAFRANCOL S.A.S. | 1 |
| Titular del registro | FARMET DISTRIBUCIONES S.A.S. | 1 |
| Descripción ATC | SUBSALICILATO DE BISMUTO | 4 |
| Descripción ATC | BISMUTO SUBCITRATO | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 6 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-bismuth_subsalicylate-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no provienen del prospecto)**: el grafo de conocimiento asocia el fármaco con las siguientes enfermedades como contraindicación: insuficiencia hepática, enfermedad hepática, enfermedad renal, epilepsia, enfermedad de la vesícula biliar, diabetes mellitus, cetoacidosis diabética, neutropenia, agranulocitosis, gota, enfermedad del sistema nervioso periférico, neuropatía periférica, abuso/dependencia de sustancias, trastornos de la coagulación, colitis por *Clostridium difficile*, enterocolitis necrosante perinatal, enfermedad cerebral, meningitis no infecciosa y piouréter.
- **Interacciones Farmacológicas**: se identificaron 64 interacciones; las 20 mostradas son de nivel moderado. Las principales corresponden a:
  - **Tetraciclinas**: doxiciclina, tetraciclina, minociclina.
  - **Antidiabéticos e insulinas**: clorpropamida, glimepirida, glipizida, gliburida, tolazamida, repaglinida, nateglinida, y varias insulinas (aspart, degludec, detemir, glargina, glulisina, humana isófana, regular e inhalada).
  - **Otros**: morfina y fenfluramina.
- El componente salicilato implica exposición sistémica a salicilatos, relevante en pacientes con diabetes, alteración de la coagulación, enfermedad renal o hepática.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción de paratifoidea se basa únicamente en el modelo (nivel L5), sin ensayos clínicos ni literatura. Además, es una infección sistémica que requiere antibióticos, por lo que un agente de acción local es poco plausible. Actualmente tampoco hay registro sanitario vigente en Colombia.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (MOA) del subsalicilato de bismuto.
- Información del prospecto (advertencias y contraindicaciones) obtenida de INVIMA, para completar el análisis de seguridad.
- Evidencia clínica o preclínica específica en paratifoidea; si se busca una dirección con más sustento, priorizar **salmonelosis** (como terapia sintomática o adyuvante) o **gingivitis**, ambas en fase de pregunta de investigación (L4).

<!-- review:begin co-lic-20261031-bismuth_subsalicylate-1 -->

> **Corrección de revisión (2026-10-31)**: Texto original: "Evidencia clínica o preclínica específica en paratifoidea; si se busca una dirección con más sustento, priorizar **salmonelosis** (como terapia sintomática o adyuvante) o **gingivitis**, ambas en fase de pregunta de investigación (L4). / Aclarar la situación regulatoria en Colombia (registros cancelados) y la viabilidad de una nueva comercialización." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-10-31. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261031-bismuth_subsalicylate-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-10-31 | Eliminado: "Aclarar la situación regulatoria en Colombia (registros cancelados) y la viabilidad de una nueva comercialización" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL1120 (bismuth subsalicylate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1120) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 6 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

