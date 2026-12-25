---
layout: default
title: Primaquine
parent: Solo Predicción del Modelo (L5)
nav_order: 534
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
monitor_inn: "primaquine"
predicted_indications: ["myiasis", "furuncular myiasis", "wound myiasis", "creeping myiasis", "toxoplasmosis", "nocardiosis", "pneumocystosis"]
description: "Primaquine: nueva indicación predicha, Miasis (myiasis) (nivel de evidencia L5). Indicación original: PRIMAQUINA"
---

# Primaquine
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **7** 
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

## Primaquine: Miasis (myiasis)
{: .text-alpha }

## Resumen en Una Frase

La primaquina es un antimalárico del grupo de las 8-aminoquinolinas; en los datos del INVIMA figura como tabletas de 15 mg. El texto de su registro sanitario solo indica el nombre del producto, sin detallar la indicación.
El modelo TxGNN predice que podría ser efectiva para **miasis**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección, por lo que se trata de una predicción puramente computacional.

<!-- review:begin co-lic-20261201s-primaquine-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "La primaquina es un antimalárico del grupo de las 8-aminoquinolinas, comercializado en Colombia como tabletas de 15 mg." Se eliminaron cifras o estados fijos de los registros sanitarios (revisión 2026-12-01), porque cambian con los datos semanales del INVIMA; las cifras y el estado actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201s-primaquine-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | PRIMAQUINA |
| Nueva Indicación Predicha | Miasis (myiasis) |
| Puntaje de Predicción TxGNN | 0.9976 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Primaquine (traducción no oficial): «El fosfato de primaquina es un fármaco antipalúdico de la clase de las 8-aminoquinolinas. El mecanismo de acción no se ha establecido por completo. Las principales hipótesis son una inhibición del sistema mitocondrial de los parásitos latentes y un estrés oxidativo generado por metabolitos reactivos en las células infectadas.» Texto original en inglés: "Primaquine phosphate is an 8-aminoquinoline antimalarial drug. The mechanism of action has not been fully established. The major assumptions are an inhibition of the mitochondrial system of dormant parasites, and an oxidative stress generated through reactive metabolites in infected cells." ([DailyMed: primaquine phosphate prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1bfbf4ae-81b8-4160-a00d-6322aadd4b59), versión del 2026-02-11; consultado el 2026-11-19). Según el conocimiento general, la primaquina es una 8-aminoquinolina activa contra las formas hepáticas latentes (hipnozoítos) de *Plasmodium vivax* y *P. ovale*, y contra los gametocitos maduros de *P. falciparum*. Se cree que actúa mediante metabolitos reactivos que generan estrés oxidativo.

La miasis es una infestación por larvas de moscas (dípteros). Es un problema distinto de la malaria, que es una infección por protozoos. **No se identifica un vínculo mecanístico plausible** entre el efecto de la primaquina sobre *Plasmodium* y la eliminación de larvas de mosca. El puntaje alto (0.9976) proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica.

La miasis se trata con extracción mecánica de las larvas, desbridamiento de las heridas y, cuando es necesario, ivermectina. Los subtipos de miasis (furunculosa, de heridas, migratoria) comparten puntajes casi idénticos del modelo TxGNN (aprendizaje profundo) (0.9973), lo que puede reflejar similitudes aprendidas entre enfermedades relacionadas y no evidencia independiente.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

---

<!-- review:begin co-lt-20261225-primaquine-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Primaquine como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT02216123](https://clinicaltrials.gov/study/NCT02216123) | Study to Assess the Incidence of Hemolysis, Safety, and Efficacy of Tafenoquine (SB-252263, WR238605) Versus Primaquine in Subjects With Plasmodium Vi… | Phase 3 | Completed | 251 | GSK Investigational Site | 2015-04-30 – 2016-11-04 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-primaquine-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19943341 | PRIMAQUINA TABLETAS 15 MG | TABLETA | PRIMAQUINA | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-primaquine-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Primaquine los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA | 1 |
| Titular del registro | FAES FARMA COLOMBIA S.A.S. | 1 |
| Descripción ATC | PRIMAQUINA | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-primaquine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones asociadas en el grafo de conocimiento** (relaciones fármaco-enfermedad de PrimeKG, no texto de prospecto): neutropenia, agranulocitosis, deficiencia de G6PD, anemia hemolítica, metahemoglobinemia por deficiencia de metahemoglobina reductasa, enfermedad por almacenamiento de glucógeno, cistinuria, galactosemia y deficiencia de piruvato deshidrogenasa E3.
- **Interacciones farmacológicas**: se registran **278 interacciones** en total. Entre las principales, de las 20 listadas:
  - **Mayor**: dolasetrón.
  - **Moderada**: famotidina, alosetrón, loperamida, bisacodilo, claritromicina, levofloxacino, ondansetrón, granisetrón, palonosetrón, lactulosa, lactitol, glicerina, aceite de ricino, citrato de magnesio, ácido picosulfúrico, sulfato de sodio y polietilenglicol.
  - **Menor**: metronidazol.

Para advertencias y contraindicaciones del prospecto, consultar el prospecto oficial.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para miasis no tiene ensayos clínicos ni literatura que la respalden (nivel L5), y no existe un mecanismo biológico plausible. Además, el tratamiento estándar ya es eficaz.

<!-- review:begin co-lic-20261105-primaquine-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el tratamiento estándar ya es eficaz y la primaquina no tiene registro sanitario vigente en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-primaquine-1 -->

**Observación adicional:** entre las demás predicciones del modelo, **malaria** (uso original, con múltiples ensayos de Fase 3) y **neumocistosis** (combinación clindamicina-primaquina como alternativa de segunda línea) cuentan con evidencia clínica real y nivel L1. Ambas se clasifican como "Proceed with Guardrails". Si se busca una vía de reposicionamiento con sustento, la neumocistosis sería un candidato más razonable que la miasis.

**Para avanzar se necesita:**
- Datos del mecanismo de acción que justifiquen un efecto sobre larvas de dípteros, o estudios preclínicos que lo demuestren.
- Estudios in vitro o in vivo de actividad larvicida de la primaquina.
- Obtener y analizar el prospecto oficial del INVIMA para completar el perfil de seguridad.
- Verificar la disponibilidad comercial en Colombia.
- Plan de tamizaje de G6PD y monitoreo hematológico en caso de cualquier uso futuro.

<!-- review:begin co-lic-20261105-primaquine-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Verificar la disponibilidad comercial en Colombia, dado que el único registro está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-primaquine-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "y la primaquina no tiene registro sanitario vigente en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que el único registro está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: primaquine phosphate prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1bfbf4ae-81b8-4160-a00d-6322aadd4b59) |
| 2026-12-01 | „comercializado como tabletas de 15 mg“ → figura en los datos del INVIMA como tabletas de 15 mg | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

