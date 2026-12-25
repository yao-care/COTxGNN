---
layout: default
title: Lamotrigine
parent: Evidencia Alta (L1-L2)
nav_order: 376
evidence_level: L2
indication_count: 2
last_modified_at: 2026-11-25
description: "Lamotrigine: nueva indicación predicha, Neoplasia del nervio trigémino (la predicción de rango 1… (nivel de evidencia L2). Indicación original: LAMOTRIGINA"
monitor_inn: "Lamotrigine"
predicted_indications: ["trigeminal nerve neoplasm", "trigeminal neuralgia"]
---

# Lamotrigine
{: .fs-9 }

Nivel de evidencia: **L2** | Indicaciones predichas: **2** 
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

## Lamotrigina: De Indicación Registrada (sin detalle) a Neoplasia del nervio trigémino
{: .text-alpha }

## Resumen en Una Frase

Lamotrigina es un anticonvulsivo bloqueador de canales de sodio; en Colombia su registro sanitario solo indica el nombre del principio activo, sin detallar la indicación.
El modelo TxGNN predice que podría ser efectivo para **neuralgia del trigémino** (segunda predicción de la lista), con **2 ensayos clínicos** y **18 publicaciones** que respaldan esta dirección.
La predicción con mayor puntaje, "neoplasia del nervio trigémino", no tiene respaldo real y se explica a continuación.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | LAMOTRIGINA (el registro no detalla la indicación; clínicamente se usa en epilepsia y trastorno bipolar) |
| Nueva Indicación Predicha | Neuralgia del trigémino (la predicción de rango 1, neoplasia del nervio trigémino, se descarta; ver nota) |
| Puntaje de Predicción TxGNN | 0.9989 (neuralgia del trigémino); 0.9997 (neoplasia del nervio trigémino) |
| Nivel de Evidencia | L2 (neuralgia del trigémino) |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 12 de 19) |
| Número de Registros Sanitarios | 19 (vigentes: 12) |
| Decisión Recomendada | Proceed with Guardrails |

**Nota sobre la predicción de rango 1:** la "neoplasia del nervio trigémino" obtuvo el puntaje más alto (0.9997), pero parece deberse a la cercanía en la red con la neuralgia del trigémino. No hay ensayos clínicos, y las dos publicaciones recuperadas tratan sobre neuralgia, no sobre tratamiento tumoral. Su nivel de evidencia es L5 y su recomendación es Hold. Por eso este informe se centra en la neuralgia del trigémino, que cuenta con evidencia real.

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Lamotrigine (traducción no oficial): «Se desconoce(n) el(los) mecanismo(s) preciso(s) mediante el(los) cual(es) la lamotrigina ejerce su acción anticonvulsiva. En modelos animales diseñados para detectar actividad anticonvulsiva, la lamotrigina fue eficaz para prevenir la propagación de las convulsiones en las pruebas de electrochoque máximo (MES) y de pentilentetrazol (scMet), y previno las convulsiones en las pruebas de posdescarga evocada visual y eléctricamente (EEAD) para la actividad antiepiléptica.» Texto original en inglés: "The precise mechanism(s) by which lamotrigine exerts its anticonvulsant action are unknown. In animal models designed to detect anticonvulsant activity, lamotrigine was effective in preventing seizure spread in the maximum electroshock (MES) and pentylenetetrazol (scMet) tests, and prevented seizures in the visually and electrically evoked after-discharge (EEAD) tests for antiepileptic activity." ([DailyMed: Lamotrigine Kit (lamotrigine) prescribing information, OWP Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=474fb321-575c-4b97-9dbe-080061652ee4), versión del 2026-10-12; consultado el 2026-11-19). Según la información farmacológica conocida, lamotrigina bloquea los canales de sodio dependientes de voltaje de forma dependiente del uso y reduce la liberación de glutamato. La base de datos farmacológica consultada la asocia con el canal Nav1.2 (en rata) y la describe como anticonvulsivo para epilepsia y trastorno bipolar.

La neuralgia del trigémino se caracteriza por descargas ectópicas de alta frecuencia en las aferencias del nervio, a menudo por compresión vascular y desmielinización focal. Bloquear los canales de sodio y reducir el glutamato puede suprimir esas descargas. Es el mismo mecanismo general de la carbamazepina, tratamiento de primera línea.

La guía de la Academia Europea de Neurología (2019) incluida en la literatura recuperada reconoce a lamotrigina como opción adicional o de segunda línea. La evidencia controlada se limita a ensayos pequeños.

---

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00913107](https://clinicaltrials.gov/study/NCT00913107) | Fase 2/3 | Completado | 21 | Eficacia y seguridad de lamotrigina frente a carbamazepina en neuralgia del trigémino; muestra pequeña |
| [NCT00203229](https://clinicaltrials.gov/study/NCT00203229) | No aplica | Completado | 20 | Estudio doble ciego, controlado con placebo, de lamotrigina añadida al tratamiento en neuralgia del trigémino (2003-2006) |

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [30860637](https://pubmed.ncbi.nlm.nih.gov/30860637/) | 2019 | Guía | Eur J Neurol | Guía de la Academia Europea de Neurología para el manejo de la neuralgia del trigémino |
| [37892981](https://pubmed.ncbi.nlm.nih.gov/37892981/) | 2023 | Revisión sistemática | Biomedicines | Revisión paraguas de fármacos para neuralgia del trigémino, con su eficacia y efectos adversos |
| [34108244](https://pubmed.ncbi.nlm.nih.gov/34108244/) | 2021 | Revisión | Pract Neurol | Guía práctica: nuevos criterios diagnósticos y decisiones de tratamiento médico y quirúrgico |
| [31908187](https://pubmed.ncbi.nlm.nih.gov/31908187/) | 2020 | Revisión | Mol Pain | Panorama desde la fisiopatología hasta los tratamientos farmacológicos |
| [38870050](https://pubmed.ncbi.nlm.nih.gov/38870050/) | 2024 | Revisión | Expert Rev Neurother | Actualización de farmacoterapia: carbamazepina y oxcarbazepina de elección; anticonvulsivos de tercera generación como alternativas |
| [38246671](https://pubmed.ncbi.nlm.nih.gov/38246671/) | 2024 | Otro | No Shinkei Geka | Menciona lamotrigina entre los fármacos eficaces de uso fuera de indicación en Japón |
| [30178160](https://pubmed.ncbi.nlm.nih.gov/30178160/) | 2018 | Otro | Drugs | Opciones farmacológicas actuales e innovadoras para neuralgia típica y atípica |

---

<!-- review:begin co-lt-20261225-lamotrigine-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Lamotrigine como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT00280059](https://clinicaltrials.gov/study/NCT00280059) | Study Of The Safety And Efficacy Of Lyrica In The Treatment Of Newly Diagnosed Partial Epilepsy | Phase 3 | Completed | 660 | Pfizer Investigational Site | 2006-08 – 2010-04 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-lamotrigine-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19935908 | LAMICTAL ® 50 MG TABLETAS DISPERSABLES. | TABLETA DISPERSABLE | LAMOTRIGINA | Vigente |
| 20001515 | LAMOTRIGINA TABLETAS 100 MG | TABLETA DISPERSABLE | LAMOTRIGINA | Vigente |
| 20001516 | LAMOTRIGINA TABLETAS 50 MG | TABLETA DISPERSABLE | LAMOTRIGINA | Vigente |
| 20060310 | LAMOTRIGINA POR 200 MG | TABLETA | LAMOTRIGINA | Vigente |
| 20067216 | LAMOTRIGINA 50MG | TABLETA DISPERSABLE | LAMOTRIGINA | Vigente |

Se muestran 5 de 19 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-lamotrigine-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Lamotrigine los datos contienen 19 registro(s): 12 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA DISPERSABLE | 11 |
| Forma farmacéutica | TABLETA | 1 |
| Titular del registro | GLAXOSMITHKLINE COLOMBIA S.A | 5 |
| Titular del registro | TECNOQUIMICAS S.A. | 3 |
| Titular del registro | HUMAX PHARMACEUTICAL S.A. | 2 |
| Titular del registro | FARMATECH S.A. | 1 |
| Titular del registro | AUROBINDO PHARMA LIMITED | 1 |
| Descripción ATC | LAMOTRIGINA | 12 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 12 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-lamotrigine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones y condiciones de riesgo según el grafo de conocimiento (no provienen del prospecto):** se asocian con lamotrigina trastornos de ansiedad, trastorno neurótico, trastorno distímico, enfermedad hepática, enfermedad de la vesícula biliar, trombocitopenia, neutropenia, agranulocitosis, anemia (incluida la macrocítica), pancitopenia, anemia aplásica idiopática, anemia aplásica y meningitis no infecciosa. Estas relaciones requieren confirmación con el prospecto.
- **Consideración adicional:** según la literatura recuperada, lamotrigina puede agravar las crisis mioclónicas en algunas epilepsias generalizadas.
- **Interacciones farmacológicas:** no se registraron interacciones con otros fármacos; solo una asociación farmacológica con el canal Nav1.2.

Para advertencias principales y contraindicaciones oficiales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Para neuralgia del trigémino existe un ensayo completado de Fase 2/3 frente a carbamazepina y un ensayo controlado con placebo, ambos pequeños (n≈20), además de guías que la reconocen como opción de segunda línea. Esto corresponde a L2. Falta información de seguridad oficial, por lo que se recomienda avanzar con cautela.

<!-- review:begin co-lic-20261105-lamotrigine-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "El único registro sanitario local está cancelado y falta información de seguridad oficial, por lo que se recomienda avanzar con cautela." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-lamotrigine-1 -->

**Para avanzar se necesita:**
- Descargar y analizar el prospecto del registro INVIMA para obtener advertencias y contraindicaciones oficiales (brecha bloqueante para el tamizaje de seguridad).
- Completar los datos de mecanismo de acción desde DrugBank.
- Obtener evidencia controlada de mayor tamaño (ensayos con más pacientes) en neuralgia del trigémino.
- Plan de monitoreo hematológico y hepático, dadas las condiciones asociadas según el modelo TxGNN (aprendizaje profundo), cuya puntuación puede reflejar similitudes aprendidas por el modelo entre enfermedades relacionadas, no evidencia biológica.
- Descartar "neoplasia del nervio trigémino" y los síndromes de epilepsia refleja (nivel L3-L5; startle epilepsy, L3, tiene solo series de casos) como líneas prioritarias hasta contar con evidencia directa.

<!-- review:begin co-lic-20261105-lamotrigine-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Confirmar si existe un producto con registro vigente en Colombia, ya que el único registro está cancelado. / Obtener evidencia controlada de mayor tamaño (ensayos con más pacientes) en neuralgia del trigémino." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-lamotrigine-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "El único registro sanitario local está cancelado y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Confirmar si existe un producto con registro vigente en Colombia, ya que el único registro está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Lamotrigine Kit (lamotrigine) prescribing information, OWP Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=474fb321-575c-4b97-9dbe-080061652ee4) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 12 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

