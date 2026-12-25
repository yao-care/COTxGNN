---
layout: default
title: Ketorolac
parent: Evidencia Alta (L1-L2)
nav_order: 368
evidence_level: L1
indication_count: 3
last_modified_at: 2026-12-23
description: "Ketorolac: nueva indicación predicha, Trastorno de Cefalea (headache disorder) (nivel de evidencia L1). Indicación original: Ketorolaco"
monitor_inn: "ketorolac"
predicted_indications: ["headache disorder", "rosacea conjunctivitis", "trigeminal autonomic cephalalgia"]
---

# Ketorolac
{: .fs-9 }

Nivel de evidencia: **L1** | Indicaciones predichas: **3** 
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

## Ketorolaco: De Ketorolaco oftálmico a Trastorno de Cefalea
{: .text-alpha }

## Resumen en Una Frase

Ketorolaco es un antiinflamatorio no esteroideo (AINE) registrado en Colombia en solución oftálmica, inyectable y tableta sublingual.
El modelo TxGNN predice que podría ser efectivo para **Trastorno de Cefalea (headache disorder)**,
con **17 ensayos clínicos** y **19 publicaciones** que actualmente respaldan esta dirección.

<!-- review:begin co-lic-20261105-ketorolac-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Ketorolaco es un antiinflamatorio no esteroideo (AINE) registrado en Colombia en solución oftálmica, inyectable y tableta sublingual, cuyos registros sanitarios figuran hoy como cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-ketorolac-1 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Ketorolaco (el registro solo indica el nombre del principio activo, sin detallar la indicación) |
| Nueva Indicación Predicha | Trastorno de Cefalea (headache disorder) |
| Puntaje de Predicción TxGNN | 0.9943 |
| Nivel de Evidencia | L1 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 6 de 11) |
| Número de Registros Sanitarios | 11 (vigentes: 6) |
| Decisión Recomendada | Proceed with Guardrails |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Ketorolac (traducción no oficial): «El ketorolaco trometamina es un antiinflamatorio no esteroideo (AINE) que presenta actividad analgésica en modelos animales. El mecanismo de acción del ketorolaco, al igual que el de otros AINE, no se conoce por completo, pero puede estar relacionado con la inhibición de la prostaglandina sintetasa.» Texto original en inglés: "Ketorolac tromethamine is a nonsteroidal anti-inflammatory drug (NSAID) that exhibits analgesic activity in animal models. The mechanism of action of ketorolac, like that of other NSAIDs, is not completely understood but may be related to prostaglandin synthetase inhibition." ([DailyMed: Toronova Ii Suik (ketorolac tromethamine) prescribing information, Advanced Rx of Tennessee, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49dd153c-10e8-505b-e063-6394a90a595f), versión del 2026-11-13; consultado el 2026-11-19). Según la farmacología conocida de la clase, ketorolaco es un inhibidor no selectivo de COX-1 y COX-2 que reduce la síntesis de prostaglandinas. Esta explicación es una inferencia a partir de la clase farmacológica y no un dato confirmado para este informe.

Las prostaglandinas participan en la inflamación neurogénica, la sensibilización trigeminovascular y la señalización del dolor en la migraña y la cefalea tensional. Por eso, un efecto antiinflamatorio y analgésico periférico y central podría explicar un beneficio en los ataques agudos de cefalea.

La indicación original registrada en Colombia (formas oftálmica, inyectable y sublingual) es de analgesia y control de la inflamación. La nueva indicación comparte el componente de dolor mediado por prostaglandinas, lo que respalda la plausibilidad mecanística de la predicción. Además, las formas inyectables ya se utilizan en la práctica de urgencias para la migraña, según los ensayos y guías revisados.

## Evidencia de Ensayos Clínicos

Se listan los ensayos más relevantes de los 17 identificados (prioridad a los que prueban ketorolaco directamente):

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00483717](https://clinicaltrials.gov/study/NCT00483717) | Fase 2 | Completado | 173 | Ketorolaco intranasal vs. placebo (doble ciego) en migraña aguda: seguridad, tolerabilidad y eficacia analgésica |
| [NCT01807234](https://clinicaltrials.gov/study/NCT01807234) | Fase 4 | Completado | 72 | Spray nasal de ketorolaco vs. sumatriptán nasal y placebo en migraña aguda |
| [NCT01011673](https://clinicaltrials.gov/study/NCT01011673) | Fase 4 | Completado | 123 | ECA: metoclopramida/difenhidramina vs. ketorolaco solo en cefalea tensional en urgencias |
| [NCT01267864](https://clinicaltrials.gov/study/NCT01267864) | Fase 4 | Completado | 330 | Valproato IV vs. metoclopramida IV vs. ketorolaco IV en migraña aguda |
| [NCT01596166](https://clinicaltrials.gov/study/NCT01596166) | Fase 4 | Completado | 56 | Ketorolaco IV con metoclopramida en migraña pediátrica en urgencias |
| [NCT02358681](https://clinicaltrials.gov/study/NCT02358681) | Fase 3 | Completado | 59 | Ketorolaco intranasal vs. intravenoso en migraña pediátrica (no inferioridad) |
| [NCT05641363](https://clinicaltrials.gov/study/NCT05641363) | Fase 3 | Completado | 171 | Comparación de tres dosis de ketorolaco en dolor agudo pediátrico (no específico de cefalea) |
| [NCT03221569](https://clinicaltrials.gov/study/NCT03221569) | Fase 4 | Desconocido | 60 | Ketamina vs. ketorolaco en cefalea tensional aguda; sin resultados confirmados |
| [NCT06083571](https://clinicaltrials.gov/study/NCT06083571) | Fase 2 | Terminado | 41 | Cóctel nasal con ketorolaco intranasal vs. ketorolaco IV en migraña pediátrica; terminado antes de tiempo |
| [NCT03081416](https://clinicaltrials.gov/study/NCT03081416) | Fase 3 | Completado | 80 | Ketamina intranasal vs. tratamiento estándar en cefaleas primarias en urgencias |

Otros ensayos identificados tienen poca relevancia directa (dispositivos de neuromodulación, fluidos IV, acupuntura) o fueron retirados sin participantes (NCT04353505, NCT01534806, NCT05983354).

<!-- review:begin co-lic-20261105-ketorolac-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Los cuatro registros sanitarios figuran como **cancelados**; actualmente no hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-ketorolac-2 -->

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [35138658](https://pubmed.ncbi.nlm.nih.gov/35138658/) | 2022 | Revisión sistemática/metaanálisis | Acad Emerg Med | Evalúa la eficacia del ketorolaco parenteral en el ataque agudo de migraña |
| [37849443](https://pubmed.ncbi.nlm.nih.gov/37849443/) | 2024 | Revisión sistemática/metaanálisis | Adv Clin Exp Med | Compara ketorolaco IV con metoclopramida en adultos con migraña |
| [23298250](https://pubmed.ncbi.nlm.nih.gov/23298250/) | 2013 | Revisión sistemática | Headache | Efectividad del ketorolaco parenteral en migraña aguda; la evidencia previa era conflictiva |
| [41321235](https://pubmed.ncbi.nlm.nih.gov/41321235/) | 2026 | Guía | Headache | Actualización 2025 de la guía de la AHS sobre farmacoterapia parenteral de la migraña en urgencias |
| [25600718](https://pubmed.ncbi.nlm.nih.gov/25600718/) | 2015 | Guía/evaluación de evidencia | Headache | Evaluación de la AHS de las terapias farmacológicas para la migraña aguda |
| [24875925](https://pubmed.ncbi.nlm.nih.gov/24875925/) | 2015 | Revisión sistemática/recomendaciones | Cephalalgia | Recomendaciones de la Sociedad Canadiense de Cefalea para migraña en urgencias |
| [24433525](https://pubmed.ncbi.nlm.nih.gov/24433525/) | 2014 | Revisión sistemática | Headache | Tratamiento parenteral de la cefalea tensional episódica |
| [35670115](https://pubmed.ncbi.nlm.nih.gov/35670115/) | 2022 | ECA | Headache | Metoclopramida IV sola vs. combinada con ketorolaco IV en niños con migraña en urgencias |
| [30783794](https://pubmed.ncbi.nlm.nih.gov/30783794/) | 2019 | ECA | Neurol Sci | Dexametasona, metoclopramida, ketorolaco y clorpromazina IV: alivio del dolor y prevención de recurrencia |
| [1514724](https://pubmed.ncbi.nlm.nih.gov/1514724/) | 1992 | ECA | Ann Emerg Med | Ketorolaco IM vs. meperidina e hidroxizina en migraña aguda (doble ciego) |

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19955848 | KENALGESIC | SOLUCION OFTALMICA | KETOROLACO | Vigente |
| 19976551 | OPHTHAKER® | SOLUCION OFTALMICA | KETOROLACO | Vigente |
| 20052475 | KETOROLACO TROMETAMINA 30 MG TABLETASUBLINGUAL | TABLETA SUBLINGUAL | KETOROLACO | Vigente |
| 20146407 | KERADOL INY 30 MG / ML | SOLUCION INYECTABLE | KETOROLAC | Vigente |
| 19935718 | KERADOL®INYECTABLE | SOLUCION INYECTABLE | KETOROLAC | Vigente |

Se muestran 5 de 11 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-ketorolac-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Ketorolac los datos contienen 11 registro(s): 6 vigente(s) y 1 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 3 |
| Forma farmacéutica | SOLUCION OFTALMICA | 2 |
| Forma farmacéutica | TABLETA SUBLINGUAL | 1 |
| Titular del registro | OFTALMOQUIMICA S.A. | 1 |
| Titular del registro | ESPECIALIDADES OFTALMOLOGICAS S.A. | 1 |
| Titular del registro | LABORATORIOS LA SANTÉ S.A. | 1 |
| Titular del registro | LABORATORIOS CHALVER DE COLOMBIA S.A.S | 1 |
| Titular del registro | LABORATORIOS CHALVER DE COLOMBIA S.A.S. | 1 |
| Titular del registro | PISA FARMACEUTICA DE COLOMBIA S.A. | 1 |
| Descripción ATC | KETOROLACO | 3 |
| Descripción ATC | KETOROLAC | 3 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 6 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-ketorolac-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones señaladas por el grafo de conocimiento (no provienen del prospecto):** úlcera péptica (incluida activa y gástrica), enfermedad hepática, enfermedad de la vesícula biliar, enfermedad inflamatoria intestinal, trastornos hipertensivos, enfermedad cardiovascular y cardíaca, infarto de miocardio, accidente cerebrovascular y trastornos cerebrovasculares, trastornos de la coagulación (incluida hemofilia), insuficiencia renal, asma, diabetes y cetoacidosis diabética, artritis reumatoide, anemias y hemoglobinopatías, y síndrome de ojo seco.
- **Interacciones farmacológicas:** se identificaron 222 interacciones. Entre las listadas, la de mayor gravedad es con **ácido acetilsalicílico (Mayor)**. Hay interacciones de nivel **moderado** con corticoides (betametasona, budesonida, dexametasona, hidrocortisona), sulfonilureas (acetohexamida, clorpropamida, glimepirida, glipizida, glibenclamida), exenatida, fenfluramina y dexfenfluramina, balsalazida, kanamicina y levofloxacino. Las interacciones con famotidina, ranitidina, cimetidina y linaclotida son de nivel menor.
- **Litio:** existe un reporte de caso de neurotoxicidad por litio al coadministrar ketorolaco (relevante en cefalea en racimos, donde se usa litio).
- **Poblaciones especiales:** se requiere precaución adicional en población pediátrica, dado que varios ensayos se realizaron en niños.

No se dispone del texto de advertencias y contraindicaciones del prospecto; se debe consultar el prospecto para confirmarlas.

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Para cefalea/migraña existen ensayos clínicos completados de Fase 3 y 4 que prueban ketorolaco directamente, además de revisiones sistemáticas, metaanálisis y guías que lo incluyen, lo que sustenta un nivel de evidencia L1. Los riesgos propios de los AINE (sangrado gastrointestinal, daño renal, eventos cardiovasculares, inhibición plaquetaria) exigen límites de dosis y duración y un cribado previo de contraindicaciones.

**Para avanzar se necesita:**
- Obtener el prospecto de INVIMA con advertencias y contraindicaciones (brecha de datos que bloquea el cribado de seguridad).
- Confirmar el mecanismo de acción en DrugBank.
- Definir la ruta de administración y la forma farmacéutica adecuadas.
- Establecer un plan de monitoreo de seguridad (función renal, riesgo gastrointestinal y cardiovascular, interacciones con litio y ácido acetilsalicílico) y criterios de precaución en pediatría.

<!-- review:begin co-lic-20261105-ketorolac-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Definir la ruta de administración y la forma farmacéutica adecuadas, y gestionar un registro sanitario, ya que todos los vigentes están cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-ketorolac-3 -->

**Otras indicaciones predichas (menor prioridad):**
- **Conjuntivitis por rosácea** (TxGNN 0.9940): sin ensayos ni literatura, nivel L5, decisión **Hold**. Solo existe una justificación plausible por la inhibición de COX en la inflamación de la superficie ocular.
- **Cefalea autonómica trigeminal** (TxGNN 0.9939): nivel L4, **pregunta de investigación**. Solo hay un ensayo de Fase 1 retirado sin participantes y literatura antigua e indirecta.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "cuyos registros sanitarios figuran hoy como cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Los cuatro registros sanitarios figuran como **cancelados**; actualmente no hay registros vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "y gestionar un registro sanitario, ya que todos los vigentes están cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Toronova Ii Suik (ketorolac tromethamine) prescribing information, Advanced Rx of Tennessee, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49dd153c-10e8-505b-e063-6394a90a595f) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 6 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

