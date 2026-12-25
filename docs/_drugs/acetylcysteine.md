---
layout: default
title: Acetylcysteine
parent: Evidencia Alta (L1-L2)
nav_order: 25
evidence_level: L1
indication_count: 10
last_modified_at: 2026-11-25
description: "Acetylcysteine: nueva indicación predicha, Enfermedad trombótica (nivel de evidencia L1). Indicación original: Acetilcisteína"
monitor_inn: "Acetylcysteine"
predicted_indications: ["thrombotic disease", "closed-angle glaucoma", "nasal cavity disease", "dry eye syndrome", "pharyngitis", "acute laryngopharyngitis", "tracheal disease", "transient ischemic attack (disease)", "laryngotracheitis", "angle-closure glaucoma"]
---

# Acetylcysteine
{: .fs-9 }

Nivel de evidencia: **L1** | Indicaciones predichas: **10** 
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

## Acetilcisteína: De Acetilcisteína (mucolítico) a Enfermedad Trombótica
{: .text-alpha }

## Resumen en Una Frase

La acetilcisteína (N-acetilcisteína, NAC) es un agente mucolítico y antioxidante, registrado en Colombia bajo la indicación genérica "acetilcisteína".
El modelo TxGNN predice que podría ser efectivo para la **enfermedad trombótica**,
con **7 ensayos clínicos** y **20 publicaciones** que actualmente respaldan esta dirección, aunque la evidencia se concentra en microangiopatías trombóticas (PTT y TA-TMA) y no en trombosis en general.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Acetilcisteína (el registro no detalla la indicación clínica) |
| Nueva Indicación Predicha | Enfermedad trombótica |
| Puntaje de Predicción TxGNN | 0.9996 |
| Nivel de Evidencia | L1 (según la clasificación de los datos compilados; ver nota en la conclusión) |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 15 de 16) |
| Número de Registros Sanitarios | 16 (vigentes: 15) |
| Decisión Recomendada | Proceed with Guardrails |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Acetylcysteine (traducción no oficial): «Se ha demostrado que la acetilcisteína reduce la extensión de la lesión hepática tras una sobredosis de paracetamol. Las dosis de paracetamol de 150 mg/kg o superiores se han asociado con hepatotoxicidad. Probablemente, la acetilcisteína protege el hígado al mantener o restablecer los niveles de glutatión, o al actuar como sustrato alternativo para la conjugación con el metabolito reactivo del paracetamol y, por tanto, para su destoxificación.» Texto original en inglés: "Acetylcysteine has been shown to reduce the extent of liver injury following acetaminophen overdose. Acetaminophen doses of 150 mg/kg or greater have been associated with hepatotoxicity. Acetylcysteine probably protects the liver by maintaining or restoring the glutathione levels, or by acting as an alternate substrate for conjugation with, and thus detoxification of, the reactive metabolite of acetaminophen." ([DailyMed: Acetadote (acetylcysteine) prescribing information, Cumberland Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=472f158a-5ab9-4308-8e49-1116e6ea3d39), versión del 2025-04-30; consultado el 2026-11-19). Según la información conocida, la acetilcisteína es un tiol con acción mucolítica y antioxidante, y su uso en patología respiratoria está bien establecido.

Mecanísticamente, el NAC puede reducir los puentes disulfuro del factor de von Willebrand (VWF), disminuyendo el tamaño de sus multímeros y su capacidad de unirse a las plaquetas. Esto está respaldado por modelos preclínicos en ratón y babuino de púrpura trombótica trombocitopénica (PTT). Además, su efecto antioxidante podría atenuar la lesión endotelial, relevante en la microangiopatía trombótica asociada a trasplante (TA-TMA).

Conviene precisar que la evidencia se concentra en microangiopatías trombóticas (PTT, TA-TMA) y en trombocitopenia inmune (PTI), y no en la trombosis en general. Existe un ensayo de Fase 3 completado, pero los datos disponibles no incluyen sus resultados, por lo que la eficacia no está confirmada.

---

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT03252925](https://clinicaltrials.gov/study/NCT03252925) | Fase 3 | Completado | 170 | NAC en microangiopatía trombótica asociada a trasplante (TA-TMA); sin resultados disponibles |
| [NCT07279610](https://clinicaltrials.gov/study/NCT07279610) | Fase 2/3 | Activo, no recluta | 44 | NAC de un solo brazo en TA-TMA; sin resultados disponibles |
| [NCT03636932](https://clinicaltrials.gov/study/NCT03636932) | Fase 2 | Completado | 40 | ECA doble ciego, cruzado: NAC para reducir el fenotipo trombótico en insuficiencia renal |
| [NCT01808521](https://clinicaltrials.gov/study/NCT01808521) | Fase 1 temprana | Completado | 3 | Estudio piloto de NAC intravenoso en sospecha de PTT; muestra demasiado pequeña |
| [NCT04368598](https://clinicaltrials.gov/study/NCT04368598) | Fase 2 | Desconocido | 44 | Dexametasona a dosis altas + NAC en trombocitopenia inmune (PTI) recién diagnosticada; relevancia indirecta |
| [NCT03460808](https://clinicaltrials.gov/study/NCT03460808) | Fase 1/2 | Desconocido | 200 | Atorvastatina + NAC + danazol en PTI resistente o recaída; relevancia indirecta |
| [NCT05551624](https://clinicaltrials.gov/study/NCT05551624) | Fase 1 temprana | Completado | 15 | Atorvastatina + NAC sobre el recuento plaquetario en PTI; relevancia indirecta |

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [41977015](https://pubmed.ncbi.nlm.nih.gov/41977015/) | 2026 | Revisión sistemática | J Clin Med | Revisión sistemática y análisis crítico del NAC en PTT |
| [42338865](https://pubmed.ncbi.nlm.nih.gov/42338865/) | 2026 | Revisión sistemática | Cureus | NAC como terapia adyuvante en PTT, recaída y enfermedad refractaria |
| [37311880](https://pubmed.ncbi.nlm.nih.gov/37311880/) | 2023 | Cohorte retrospectiva | Ann Hematol | Asociación entre NAC y mortalidad hospitalaria en PTT adquirida; su uso sigue siendo controvertido |
| [28011677](https://pubmed.ncbi.nlm.nih.gov/28011677/) | 2017 | Preclínico (ratón/babuino) | Blood | NAC en modelos animales de PTT |
| [32243196](https://pubmed.ncbi.nlm.nih.gov/32243196/) | 2020 | Revisión | Expert Rev Hematol | Fármacos reposicionados y nuevos agentes en PTT, incluido el NAC |
| [28416507](https://pubmed.ncbi.nlm.nih.gov/28416507/) | 2017 | Revisión | Blood | Visión general de la PTT y su fisiopatología |
| [33540569](https://pubmed.ncbi.nlm.nih.gov/33540569/) | 2021 | Revisión | J Clin Med | Fisiopatología, diagnóstico y manejo de la PTT |
| [36410267](https://pubmed.ncbi.nlm.nih.gov/36410267/) | 2022 | Revisión | J Infect Public Health | NAC en COVID-19, con estado protrombótico y estrés oxidativo |
| [32614622](https://pubmed.ncbi.nlm.nih.gov/32614622/) | 2021 | Revisión | Platelets | Estrategias antiplaquetarias dirigidas a VWF y GPIb |
| [34448938](https://pubmed.ncbi.nlm.nih.gov/34448938/) | 2021 | Revisión | Lung | Uso de tioles en COVID-19 |

---

<!-- review:begin co-lt-20261225-acetylcysteine-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Acetylcysteine como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT07543458](https://clinicaltrials.gov/study/NCT07543458) | Treatments for Moderate and Severe Dengue | Phase 3 | Not Yet Recruiting | 8800 | Centro de Atención y Diagnóstico de Enfermedades Infecciosas · FOSCAL · Fundación Valle del Lili y 1 centro(s) más | 2027-03-01 – 2031-07-31 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-acetylcysteine-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19904497 | FLUIMUCIL® 2% | JARABE | ACETILCISTEINA | Vigente |
| 19929593 | AFLUX JARABE LISTO | SOLUCION ORAL | ACETILCISTEINA | Vigente |
| 19969414 | ACETILCISTEINA600 MG SOBRES POR 1.5 G | GRANULOS | ACETILCISTEINA | Vigente |
| 19970253 | RINOFLUIMUCIL ® SOLUCION NASAL | SOLUCIONNASAL | ACETILCISTEINA | Vigente |
| 20003535 | ZIFLUVIS 600 MG | GRANULOS | ACETILCISTEINA | Vigente |

Se muestran 5 de 16 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-acetylcysteine-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Acetylcysteine los datos contienen 16 registro(s): 15 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | GRANULOS | 5 |
| Forma farmacéutica | JARABE | 3 |
| Forma farmacéutica | TABLETA EFERVESCENTE | 3 |
| Forma farmacéutica | SOLUCION ORAL | 1 |
| Forma farmacéutica | SOLUCIONNASAL | 1 |
| Forma farmacéutica | POLVO | 1 |
| Forma farmacéutica | SOLUCIÓN CONCENTRADA PARA INFUSIÓN | 1 |
| Titular del registro | ZAMBON COLOMBIA S.A. | 2 |
| Titular del registro | LABORATORIOS ECAR S.A. | 2 |
| Titular del registro | LABORATORIOS SIEGFRIED S.A.S. | 2 |
| Titular del registro | GENOMMA LAB COLOMBIA LTDA. | 2 |
| Titular del registro | TECNOFAR TQ S.A.S | 1 |
| Titular del registro | BIOQUIFAR PHARMACEUTICA S.A. | 1 |
| Titular del registro | otros 5 valor(es) | 5 |
| Descripción ATC | ACETILCISTEINA | 13 |
| Descripción ATC | COMBINACIONES | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 15 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-acetylcysteine-1 -->

## Consideraciones de Seguridad

- **Enfermedades con contraindicación según el grafo de conocimiento** (relaciones fármaco-enfermedad del grafo PrimeKG, no texto de prospecto): úlcera péptica, trastorno hipotensivo, insuficiencia respiratoria, asma, enfermedad bronquial y várices esofágicas.
- **Interacciones farmacológicas**: se identificaron 100 interacciones. Entre las principales con nivel clasificado:
  - Insulina humana inhalada de acción rápida: **moderada**.
  - Carbón activado: **leve**.
  - Otras (manitol, bupropión, calcitriol, pantoprazol, glimepirida, doxiciclina, morfina, metformina, omeprazol, sucralfato, entre otras): nivel no clasificado.

Para advertencias y contraindicaciones del prospecto, consultar el prospecto oficial.

---

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Existe un ensayo de Fase 3 completado (NCT03252925) y otro de Fase 2/3 en curso en TA-TMA, además de revisiones sistemáticas en PTT y respaldo preclínico del mecanismo. Sin embargo, no se dispone de resultados publicados de los ensayos, la evidencia se limita a microangiopatías trombóticas y el nivel L1 requiere ≥2 ECA de Fase 3 completados, criterio que los datos disponibles no cumplen estrictamente (solo hay un ensayo de Fase 3 completado), por lo que el nivel real podría ser inferior.

<!-- review:begin co-lic-20261105-acetylcysteine-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Sin embargo, no se dispone de resultados publicados de los ensayos, la evidencia se limita a microangiopatías trombóticas y el nivel L1 requiere ≥2 ECA de Fase 3 completados, criterio que los datos disponibles no cumplen estrictamente (solo hay un ensayo de Fase 3 completado), por lo que el nivel real podría ser inferior. Además, los tres registros sanitarios colombianos están cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-acetylcysteine-1 -->

**Para avanzar se necesita:**
- Obtener los resultados del ensayo NCT03252925 y del NCT07279610.
- Confirmar el nivel de evidencia con los resultados reales de los ensayos.
- Delimitar la indicación a microangiopatías trombóticas (PTT, TA-TMA) en lugar de enfermedad trombótica en general.
- Descargar y analizar el prospecto en INVIMA para completar advertencias y contraindicaciones (brecha de seguridad bloqueante).
- Consultar el mecanismo de acción en DrugBank.
- Evaluar la situación regulatoria en Colombia.
- Plan de monitoreo de seguridad, considerando las enfermedades con contraindicación en el grafo (asma, enfermedad bronquial, úlcera péptica, hipotensión, várices esofágicas).

<!-- review:begin co-lic-20261105-acetylcysteine-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Evaluar la situación regulatoria en Colombia, dado que no hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-acetylcysteine-2 -->

---

### Otras indicaciones predichas (referencia)

| Indicación | Puntaje TxGNN | Nivel | Recomendación |
|------|------|------|------|
| Síndrome de ojo seco | 0.9987 | L2 | Proceed with Guardrails (mayor respaldo para la formulación de quitosano-NAC; sin ensayo de Fase 3) |
| Enfermedad de la cavidad nasal | 0.9992 | L4 | Hold |
| Faringitis | 0.9980 | L4 | Hold |
| Enfermedad traqueal | 0.9957 | L4 | Hold |
| Ataque isquémico transitorio | 0.9953 | L4 | Hold |
| Glaucoma de ángulo cerrado, laringofaringitis aguda, laringotraqueítis | — | L5 | Hold (sin ensayos ni literatura) |

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Además, los tres registros sanitarios colombianos están cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que no hay registros vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Acetadote (acetylcysteine) prescribing information, Cumberland Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=472f158a-5ab9-4308-8e49-1116e6ea3d39) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 15 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

