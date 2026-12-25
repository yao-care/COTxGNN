---
layout: default
title: Metoclopramide
parent: Solo Predicción del Modelo (L5)
nav_order: 438
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-25
description: "Metoclopramide: nueva indicación predicha, Gastroduodenitis (nivel de evidencia L5). Indicación original: No especificada en el registro (el texto aprobado solo indica \"METOCL…"
monitor_inn: "metoclopramide"
predicted_indications: ["gastroduodenitis", "peptic ulcer perforation"]
---

# Metoclopramide
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **2** 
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

## Metoclopramida: De Indicación No Especificada en el Registro a Gastroduodenitis
{: .text-alpha }

## Resumen en Una Frase

La metoclopramida es un fármaco procinético y antiemético con registros sanitarios en Colombia, aunque el texto de indicación del registro solo repite el nombre del fármaco.
El modelo TxGNN predice que podría ser efectivo para **úlcera gástrica**, con **1 ensayo clínico** (de uso procedimental, no terapéutico) y **20 publicaciones**, en su mayoría revisiones antiguas, que respaldan esta dirección de forma indirecta.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No especificada en el registro (el texto aprobado solo indica "METOCLOPRAMIDA") |
| Nueva Indicación Predicha | Úlcera gástrica |
| Puntaje de Predicción TxGNN | 0.9990 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 16 de 16) |
| Número de Registros Sanitarios | 16 (vigentes: 16) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Metoclopramide (traducción no oficial): «La metoclopramida estimula la motilidad del tracto gastrointestinal superior sin estimular las secreciones gástricas, biliares ni pancreáticas. El mecanismo de acción exacto de la metoclopramida en el tratamiento del reflujo gastroesofágico y de la gastroparesia diabética aguda y recurrente no se ha establecido por completo.» Texto original en inglés: "Metoclopramide stimulates motility of the upper gastrointestinal tract without stimulating gastric, biliary, or pancreatic secretions. The exact mechanism of action of metoclopramide in the treatment of gastroesophageal reflux and acute and recurrent diabetic gastroparesis has not been fully established." ([DailyMed: Reglan (metoclopramide hydrochloride) prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de55c133-eb08-4a35-91a2-5dc093027397), versión del 2026-02-09; consultado el 2026-11-19). Según la información de las fuentes consultadas, la metoclopramida es un antagonista del receptor de dopamina D2 y agonista del receptor 5-HT4 que mejora el vaciamiento gástrico y la motilidad antroduodenal. Mecanísticamente, podría ser útil en cuadros ulcerosos acompañados de vaciamiento gástrico retardado o reflujo.

La relación con la nueva indicación es indirecta. La metoclopramida no tiene acción cicatrizante de la úlcera ni antisecretora; de hecho, un estudio doble ciego en voluntarios sanos (PMID 6782467) no halló cambios significativos en la gastrina ni en la secreción ácida. Un estudio preclínico en ratas (PMID 2730234, indexado en otra predicción) sugirió un efecto protector frente a úlceras inducidas, pero no hay confirmación clínica.

El único ensayo registrado usa la metoclopramida como premedicación antes de la endoscopia en hemorragia digestiva alta, es decir, un uso de apoyo al procedimiento y no un tratamiento de la úlcera. La puntuación alta del modelo parece reflejar la cercanía en la red de conocimiento con otras entidades gastrointestinales, más que evidencia biológica o clínica directa.

---

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT05746377](https://clinicaltrials.gov/study/NCT05746377) | Fase 4 | Desconocido | 60 | Ensayo aleatorizado doble ciego de metoclopramida como premedicación en hemorragia digestiva alta, para evaluar la necesidad de repetir la endoscopia y la visibilidad de la pared gástrica. No evalúa la cicatrización de la úlcera. |

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [786607](https://pubmed.ncbi.nlm.nih.gov/786607/) | 1976 | Revisión | Drugs | Revisión de propiedades farmacológicas y uso clínico de la metoclopramida, incluido su papel en la endoscopia de urgencia en hemorragia digestiva alta. |
| [8095331](https://pubmed.ncbi.nlm.nih.gov/8095331/) | 1993 | Revisión | Postgraduate Medicine | Estrategias terapéuticas para úlceras y esofagitis por reflujo que no responden a los tratamientos estándar. |
| [11879596](https://pubmed.ncbi.nlm.nih.gov/11879596/) | 2002 | Revisión | Current Treatment Options in Gastroenterology | Dispepsia funcional (no ulcerosa) y utilidad de evaluar el vaciamiento gástrico. |
| [12825960](https://pubmed.ncbi.nlm.nih.gov/12825960/) | 2003 | Revisión | Drugs | Gastroparesia diabética y opciones de tratamiento limitadas. |
| [8686797](https://pubmed.ncbi.nlm.nih.gov/8686797/) | 1996 | Revisión | American Journal of Surgery | Vaciamiento gástrico retardado tras cirugía gástrica, a menudo por enfermedad ulcerosa péptica. |
| [797497](https://pubmed.ncbi.nlm.nih.gov/797497/) | 1976 | Revisión | Clinical Pharmacokinetics | Fármacos, enfermedades (incluida la úlcera gástrica) y alteración del vaciamiento gástrico. |
| [6782467](https://pubmed.ncbi.nlm.nih.gov/6782467/) | 1981 | Estudio cruzado aleatorizado doble ciego | MMW Munch Med Wochenschr | Ni domperidona ni metoclopramida modificaron de forma significativa la gastrina ni la secreción ácida en 12 voluntarios sanos. |
| [579607](https://pubmed.ncbi.nlm.nih.gov/579607/) | 1978 | Simposio/revisión | Canadian Journal of Surgery | Tratamiento médico de la úlcera péptica; se menciona el efecto de la metoclopramida sobre el vaciamiento gástrico. |

Nota: la literatura recuperada consiste sobre todo en revisiones antiguas sobre motilidad gástrica, gastroparesia y reflujo; no hay ensayos clínicos que demuestren la cicatrización de úlceras con metoclopramida.

<!-- review:begin co-lic-20261105-metoclopramide-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Los cuatro registros están cancelados; actualmente no hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-metoclopramide-1 -->

---

<!-- review:begin co-lt-20261225-metoclopramide-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Metoclopramide como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT02907632](https://clinicaltrials.gov/study/NCT02907632) | Methoclopramide for Gastroesophageal Reflux in Premature Infants | Phase 4 | Completed | 490 | Nathalie Charpak | 2017-04-26 – 2019-01-31 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-metoclopramide-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 1980019 | METOCLOPRAMIDA 10 MG TABLETAS | TABLETA | METOCLOPRAMIDA | Vigente |
| 19909576 | METOCLOPRAMIDA 10 MG TABLETAS | TABLETA | METOCLOPRAMIDA | Vigente |
| 19927476 | PLASIL® INYECTABLE | SOLUCION INYECTABLE | METOCLOPRAMIDA | Vigente |
| 19930423 | METOCLOPRAMIDA 4 MG / ML GOTAS | SOLUCION ORAL | METOCLOPRAMIDA | Vigente |
| 19933831 | METOCLOPRAMIDA 4 MG/ML GOTAS | SOLUCION ORAL | METOCLOPRAMIDA | Vigente |

Se muestran 5 de 16 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-metoclopramide-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Metoclopramide los datos contienen 16 registro(s): 16 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA | 8 |
| Forma farmacéutica | SOLUCION ORAL | 5 |
| Forma farmacéutica | SOLUCION INYECTABLE | 2 |
| Forma farmacéutica | SUSPENSION ORAL | 1 |
| Titular del registro | PENTACOOP S.A. | 2 |
| Titular del registro | LABORATORIOS ARMOFAR LIMITADA - ARMOFAR LTDA. | 2 |
| Titular del registro | AMERICAN GENERICS S.A.S. | 1 |
| Titular del registro | LABORATORIOS BUSSIE S.A | 1 |
| Titular del registro | LABORATORIOS BUSSIÉ S.A. | 1 |
| Titular del registro | LABORATORIO PROFESIONAL FARMACEUTICO S.A.S. - LABORATORIOS LAPROFF S.A.S. | 1 |
| Titular del registro | otros 8 valor(es) | 8 |
| Descripción ATC | METOCLOPRAMIDA | 16 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 16 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-metoclopramide-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no provienen del prospecto):** hipertensión, epilepsia, trastornos de ansiedad, porfiria, cirrosis hepática, insuficiencia renal, feocromocitoma, úlcera péptica activa, síndrome neuroléptico maligno, discinesia tardía, enfermedad de Parkinson y otros trastornos parkinsonianos, distonía de torsión, entre otras.
- **Interacciones farmacológicas:** se identificaron 670 interacciones potenciales. Entre las de nivel **mayor** figuran **tramadol** y **amisulprida**. Hay numerosas interacciones de nivel moderado, por ejemplo con opioides (fentanilo, codeína, dihidrocodeína, alfentanilo), benzodiacepinas (alprazolam), antihistamínicos (clorfeniramina, cetirizina), amitriptilina, amantadina, etanol y abiraterona.

Nota importante: la contraindicación por úlcera péptica activa figura en el grafo de conocimiento, lo que debe aclararse antes de considerar cualquier uso en enfermedad ulcerosa. Además, los procinéticos generalmente no se recomiendan ante sospecha de obstrucción mecánica o perforación.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La evidencia se limita al nivel L4: un único ensayo de uso procedimental y literatura mayormente indirecta, sin demostración de efecto cicatrizante ni antisecretor. A esto se suma una señal de contraindicación en úlcera péptica activa.

<!-- review:begin co-lic-20261125b-metoclopramide-1 -->

> **Corrección de revisión (2026-11-25)**: Texto original: "A esto se suman la ausencia de registros vigentes en Colombia y una señal" Corregido según los datos del INVIMA: el medicamento cuenta con registros sanitarios vigentes; se quitó la premisa de que no hay registros vigentes o de que habría que reactivar o volver a solicitar el registro. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261125b-metoclopramide-1 -->

**Para avanzar se necesita:**
- Obtener y analizar el prospecto (advertencias y contraindicaciones oficiales), ya que esta información falta y bloquea el análisis de seguridad.
- Obtener datos del mecanismo de acción desde fuentes farmacológicas de referencia.
- Aclarar la indicación original aprobada, pues el registro solo repite el nombre del fármaco.
- Valorar si el posible beneficio se limita a síntomas (náuseas, vaciamiento retardado) o a uso procedimental, en lugar de tratamiento de la úlcera.
- Generar estudios clínicos específicos que evalúen la cicatrización de la úlcera, y resolver la contradicción con la contraindicación en úlcera péptica activa.

<!-- review:begin co-lic-20261105-metoclopramide-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Generar estudios clínicos específicos que evalúen la cicatrización de la úlcera, y resolver la contradicción con la contraindicación en úlcera péptica activa. / Confirmar la situación regulatoria: los registros están cancelados, por lo que cualquier uso requeriría un nuevo trámite ante INVIMA." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-metoclopramide-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Los cuatro registros están cancelados; actualmente no hay registros vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Confirmar la situación regulatoria: los registros están cancelados, por lo que cualquier uso requeriría un nuevo trámite ante INVIMA" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Reglan (metoclopramide hydrochloride) prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de55c133-eb08-4a35-91a2-5dc093027397) |
| 2026-11-25 | Eliminado: «A esto se suman la ausencia de registros vigentes en Colombia y una…» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 16 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

