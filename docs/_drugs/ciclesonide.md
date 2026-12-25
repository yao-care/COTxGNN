---
layout: default
title: Ciclesonide
parent: Solo Predicción del Modelo (L5)
nav_order: 156
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Ciclesonide: nueva indicación predicha, Eccema atópico (nivel de evidencia L5). Indicación original: Ciclesonida"
monitor_inn: "Ciclesonide"
predicted_indications: ["atopic eczema", "2-hydroxyethyl methacrylate sensitization", "dermatitis, atopic", "bronchitis", "contact dermatitis"]
---

# Ciclesonide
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

## Ciclesonida: De Indicación Registrada (Ciclesonida inhalada) a Eccema Atópico
{: .text-alpha }

## Resumen en Una Frase

Ciclesonida es un corticosteroide inhalado (profármaco) que cuenta con registros sanitarios en Colombia, en solución para inhalación; su indicación aparece registrada solo con el nombre del principio activo.
El modelo TxGNN predice que podría ser efectivo para **eccema atópico**, pero **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: es únicamente una predicción computacional.

<!-- review:begin co-lic-20261105-ciclesonide-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Ciclesonida es un corticosteroide inhalado (profármaco) que cuenta con registros sanitarios en Colombia, hoy cancelados, en solución para inhalación; su indicación aparece registrada solo con el nombre del principio activo." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-ciclesonide-2 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Ciclesonida (el registro no detalla la indicación; la literatura la describe como asma persistente) |
| Nueva Indicación Predicha | Eccema atópico |
| Puntaje de Predicción TxGNN | 0.9996 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Ciclesonida es un corticosteroide inhalado que actúa como profármaco: las esterasas lo convierten en su metabolito activo, desisobutiril-ciclesonida, que se une al receptor de glucocorticoides (NR3C1). La afinidad del metabolito activo es muy superior a la del fármaco original (IC50 de 1,75 nM frente a 210 nM). Los datos compilados para este informe no incluyen una descripción detallada del mecanismo de acción original, por lo que este análisis se basa en el conocimiento de clase.

El eccema atópico es una enfermedad inflamatoria de la piel con un fuerte componente de inflamación de tipo Th2. La supresión de la inflamación mediada por el receptor de glucocorticoides es mecanísticamente plausible, y es el mismo fundamento por el que se usan corticosteroides tópicos en esta enfermedad. Sin embargo, se trata de un argumento de clase y no de evidencia específica de ciclesonida.

Debe tenerse en cuenta que la entrada "dermatitis atópica" (3.º lugar de la predicción) es la misma enfermedad que "eccema atópico" con otro nombre. No constituye una corroboración independiente y no debe contarse como apoyo adicional.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para eccema atópico.

*Otras predicciones del modelo con literatura (evidencia indirecta):*

| PMID | Año | Tipo | Revista | Indicación | Hallazgos Principales |
|------|-----|------|------|------|---------|
| [25515181](https://pubmed.ncbi.nlm.nih.gov/25515181/) | 2015 | Revisión (guía) | Basic & Clinical Pharmacology & Toxicology | Bronquitis | Guía finlandesa sobre diagnóstico y farmacoterapia de la EPOC estable; aporta contexto indirecto sobre corticosteroides inhalados como clase, no datos de eficacia de ciclesonida |
| [22957490](https://pubmed.ncbi.nlm.nih.gov/22957490/) | 2012 | Reporte de caso | Contact Dermatitis | Dermatitis de contacto | Dermatitis alérgica sistémica por budesonida inhalada, con reactividad cruzada en pruebas de parche con ciclesonida; es una señal de seguridad, contraria a la dirección de reposicionamiento |

---

## Otras Predicciones del Modelo

| Posición | Indicación | Puntaje TxGNN | Nivel | Comentario |
|------|------|------|------|------|
| 2 | Sensibilización al metacrilato de 2-hidroxietilo (HEMA) | 0.9976 | L5 | Alergia de contacto; el tratamiento principal es evitar el alérgeno, por lo que la necesidad clínica es poco clara |
| 4 | Bronquitis | 0.9970 | L4 | Coherente con la acción antiinflamatoria de la vía aérea; solo evidencia indirecta |
| 5 | Dermatitis de contacto | 0.9925 | L4 | La única publicación es una señal de seguridad (alergia), no de eficacia |

---

<!-- review:begin co-lt-20261225-ciclesonide-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Ciclesonide como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT01333800](https://clinicaltrials.gov/study/NCT01333800) | Cost-effectiveness Study of Beclomethasone Versus Ciclesonide as Controller Medications in Pediatric Asthma | Phase 4 | Completed | 94 | Hospital San Rafael | 2010-07 – 2010-12 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-ciclesonide-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20137070 | CICLOVENT® 160 MCG | SOLUCION PARA INHALACION | CICLESONIDA | Vigente |
| 20137073 | CICLOVENT® 80 MCG | SOLUCION PARA INHALACION | CICLESONIDA | Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-ciclesonide-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Ciclesonide los datos contienen 2 registro(s): 2 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION PARA INHALACION | 2 |
| Titular del registro | CIPLA LTD | 2 |
| Descripción ATC | CICLESONIDA | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 2 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-ciclesonide-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no provienen del prospecto):** queratitis por herpes simple, insuficiencia suprarrenal, enfermedad de Addison, osteoporosis (incluida la posmenopáusica), enfermedades fúngicas, dermatofitosis, hipertensión ocular, glaucoma e infecciones parasitarias.
- **Señal de alergia:** existe un reporte de caso de dermatitis alérgica sistémica por budesonida inhalada con reactividad cruzada con ciclesonida en pruebas de parche.
- **Interacciones:** la consulta no encontró interacciones con otros fármacos; solo se registró su diana farmacológica, el receptor de glucocorticoides.
- **Contexto de clase:** la guía de EPOC citada indica que se debe verificar el riesgo de neumonía asociado a corticosteroides inhalados.

<!-- review:begin co-lic-20261105-ciclesonide-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Ambos registros pertenecen a CIPLA LTD y se encuentran cancelados; actualmente no hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-ciclesonide-3 -->

No se dispone de las advertencias y contraindicaciones del prospecto de INVIMA; consultar el prospecto para información de seguridad completa.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
El puntaje del modelo es alto (0.9996), pero no hay ensayos clínicos ni literatura para ciclesonida en eccema atópico (nivel L5). Además, no se cuenta con datos de seguridad del prospecto, lo que limita la viabilidad práctica.

<!-- review:begin co-lic-20261105-ciclesonide-4 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, los registros en Colombia están cancelados y no se cuenta con datos de seguridad del prospecto, lo que limita la viabilidad práctica." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-ciclesonide-4 -->

**Para avanzar se necesita:**
- Obtener y revisar el prospecto de INVIMA (advertencias y contraindicaciones).
- Completar los datos del mecanismo de acción original desde DrugBank.
- Realizar una revisión de literatura específica de ciclesonida en eccema atópico y comparar con corticosteroides tópicos ya aprobados.
- Evaluar la compatibilidad de vía de administración: la forma disponible es inhalada y la indicación predicha es cutánea.

<!-- review:begin co-lic-20261031-ciclesonide-1 -->

> **Corrección de revisión (2026-10-31)**: Texto original: "Evaluar la compatibilidad de vía de administración: la forma disponible es inhalada y la indicación predicha es cutánea. / Aclarar la situación regulatoria (registros cancelados) y la necesidad clínica frente a las alternativas existentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-10-31. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261031-ciclesonide-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-10-31 | Eliminado: "Aclarar la situación regulatoria (registros cancelados) y la necesidad clínica frente a las alternativas existentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "hoy cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Ambos registros pertenecen a CIPLA LTD y se encuentran cancelados; actualmente no hay registros vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "los registros en Colombia están cancelados y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 2 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

