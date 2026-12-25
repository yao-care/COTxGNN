---
layout: default
title: Vinblastine
parent: Evidencia Moderada (L3-L4)
nav_order: 660
evidence_level: L4
indication_count: 10
last_modified_at: 2026-11-24
description: "Vinblastine: nueva indicación predicha, Rabdomiosarcoma (nivel de evidencia L4). Indicación original: Vinblastina"
monitor_inn: "vinblastine"
predicted_indications: ["rhabdomyosarcoma (disease)", "botryoid-type embryonal rhabdomyosarcoma of the vagina", "parameningeal embryonal rhabdomyosarcoma", "embryonal extrahepatic bile duct rhabdomyosarcoma", "prostate embryonal rhabdomyosarcoma", "extrahepatic bile duct rhabdomyosarcoma", "liver sarcoma", "monocytic leukemia", "neuroblastoma", "ganglioneuroblastoma (disease)"]
---

# Vinblastine
{: .fs-9 }

Nivel de evidencia: **L4** | Indicaciones predichas: **10** 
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

## Vinblastina: De Indicación Registrada (Vinblastina) a Rabdomiosarcoma
{: .text-alpha }

## Resumen en Una Frase

Vinblastina es un alcaloide de la vinca, con registros sanitarios en Colombia como medicamento antineoplásico inyectable.
El modelo TxGNN predice que podría ser efectivo para **rabdomiosarcoma**,
con **0 ensayos clínicos** registrados y **7 publicaciones** (en su mayoría reportes de caso, estudios preclínicos y series antiguas) que respaldan esta dirección de forma indirecta.

<!-- review:begin co-lic-20261105-vinblastine-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Vinblastina es un alcaloide de la vinca, con registros sanitarios en Colombia como medicamento antineoplásico inyectable, actualmente cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-vinblastine-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Vinblastina (el registro sanitario solo indica el nombre del principio activo, sin texto detallado de indicación) |
| Nueva Indicación Predicha | Rabdomiosarcoma |
| Puntaje de Predicción TxGNN | 0.9986 |
| Nivel de Evidencia | L4 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Los datos compilados para este informe no incluyen una descripción detallada del mecanismo de acción. Según el conocimiento farmacológico general, la vinblastina es un alcaloide de la vinca que inhibe la polimerización de los microtúbulos y detiene las células en metafase. Este efecto antimitótico es plausible frente a células de sarcoma de proliferación rápida.

La indicación original registrada en Colombia no está detallada, pero la vinblastina es un fármaco antineoplásico. El rabdomiosarcoma es un sarcoma de tejidos blandos, en su mayoría pediátrico, y la literatura describe regímenes con vinblastina en este tipo de tumores: un estudio piloto de régimen metronómico pediátrico de cuatro fármacos, y casos clínicos donde combinaciones con cisplatino y vinblastina produjeron respuestas en rabdomiosarcoma refractario. Un estudio preclínico también muestra una interacción sinérgica entre inhibidores de PLK1 y fármacos desestabilizadores de microtúbulos en modelos de rabdomiosarcoma.

Hay que ser prudente: la evidencia es indirecta o anecdótica, y en las combinaciones no se puede aislar la contribución propia de la vinblastina. El modelo también predice varios subtipos de rabdomiosarcoma (vaginal botrioide, parameníngeo, de vía biliar, de próstata), casi todos sin ningún estudio de respaldo.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [38050209](https://pubmed.ncbi.nlm.nih.gov/38050209/) | 2023 | Reporte de caso/Revisión | Medicine | Rabdomiosarcoma perianal en una adulta; tras progresión con otros esquemas, el esquema con nivolumab, dacarbazina, cisplatino y vinblastina logró respuesta parcial |
| [41216926](https://pubmed.ncbi.nlm.nih.gov/41216926/) | 2026 | Cohorte (indirecta) | Pediatric Blood & Cancer | Resultados de los ensayos CWS-96 y CWS-2002P en sarcomas de tejidos blandos no rabdomiosarcoma localizados en niños y adolescentes |
| [22156656](https://pubmed.ncbi.nlm.nih.gov/22156656/) | 2011 | Estudio piloto | Oncotarget | Estudio piloto de un régimen metronómico pediátrico de cuatro fármacos |
| [2451411](https://pubmed.ncbi.nlm.nih.gov/2451411/) | 1987 | Reporte de caso/Revisión | Hinyokika Kiyo | Rabdomiosarcoma prostático refractario en un niño; la combinación cisplatino, vinblastina y peplomicina redujo rápidamente la masa pélvica |
| [3329524](https://pubmed.ncbi.nlm.nih.gov/3329524/) | 1987 | Preclínico | Anti-Cancer Drug Design | Selectividad terapéutica de los alcaloides de la vinca en xenoinjertos de rabdomiosarcoma humano en ratones |
| [26024389](https://pubmed.ncbi.nlm.nih.gov/26024389/) | 2015 | Preclínico | Cell Death & Differentiation | Letalidad sintética entre inhibidores de PLK1 y fármacos desestabilizadores de microtúbulos en modelos de rabdomiosarcoma |
| [14328283](https://pubmed.ncbi.nlm.nih.gov/14328283/) | 1965 | Revisión (histórica) | British Journal of Clinical Practice | Revisión histórica de quimioterapia tumoral en niños (sin resumen disponible) |

No se encontraron ensayos controlados aleatorizados para esta indicación.

**Evidencia adicional en subtipos:** para el rabdomiosarcoma embrionario de próstata hay dos reportes de caso japoneses de los años 80 (PMID [2417460](https://pubmed.ncbi.nlm.nih.gov/2417460/) y [2444085](https://pubmed.ncbi.nlm.nih.gov/2444085/)), de los cuales solo el primero usó vinblastina (con cisplatino y bleomicina). Los demás subtipos no tienen literatura.

<!-- review:begin co-lic-20261105-vinblastine-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Actualmente no hay registros vigentes en Colombia; un uso futuro requeriría un nuevo registro o importación bajo un trámite especial." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-vinblastine-2 -->

---

<!-- review:begin co-lt-20261225-vinblastine-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Vinblastine como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT00002823](https://clinicaltrials.gov/study/NCT00002823) | Combination Chemotherapy Compared With No Treatment Following Surgery in Treating Patients With Non-small Cell Lung Cancer | Phase 3 | Completed | 3300 | Hospital Militar Central · Instituto Nacional De Cancerologia | 1995-02 |
| [NCT03407144](https://clinicaltrials.gov/study/NCT03407144) | Safety and Efficacy of Pembrolizumab (MK-3475) in Children and Young Adults With Classical Hodgkin Lymphoma (MK-3475-667/KEYNOTE-667) | Phase 2 | Active Not Recruiting | 340 | Hospital Pablo Tobon Uribe-Hematology ( Site 0565) · Organizacion Clinica Bonnadona-Prevenir S.A.S. ( Site 0529) · Instituto Nacional De Cancerologia ( Site 0566) y 1 centro(s) más | 2018-04-09 – 2027-02-12 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 2 registros; la tabla muestra 2, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-vinblastine-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20099893 | VINBLASTINA SULFATO 10 MG | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | VINBLASTINA | Vigente |
| 20134951 | VINCABLAS® 10 MG/VIAL | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | VINBLASTINA | Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Citotóxico convencional (alcaloide de la vinca, antimitótico) |
| Riesgo de Mielosupresión | Alto: el grafo de conocimiento asocia el fármaco con neutropenia, agranulocitosis y trombocitopenia como condiciones de precaución |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Hemograma con diferencial, función hepática (incluida bilirrubina), función neurológica periférica |
| Protección en Manejo | Debe seguir las regulaciones de manejo de fármacos citotóxicos |

---

<!-- review:begin co-lf-20261225-vinblastine-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Vinblastine los datos contienen 2 registro(s): 2 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | 2 |
| Titular del registro | BLAU FARMACEUTICA COLOMBIA S.A.S | 1 |
| Titular del registro | AL PHARMA S.A.S. | 1 |
| Descripción ATC | VINBLASTINA | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 2 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-vinblastine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones/precauciones según el grafo de conocimiento (no provienen del prospecto):** insuficiencia hepática, neutropenia, agranulocitosis, trombocitopenia, enfermedad y neuropatía del sistema nervioso periférico, hiperbilirrubinemia (incluido el síndrome de Gilbert), enfermedad pulmonar, isquemia miocárdica y enfermedad coronaria, enfermedades infecciosas (incluidas las fúngicas y la dermatofitosis), además de trastornos de ansiedad, neuróticos y distímicos.
- **Interacciones farmacológicas:** se identificaron 371 interacciones potenciales. Entre las principales:
  - **Mayor:** claritromicina.
  - **Moderadas:** aprepitant, rolapitant, dexametasona, metronidazol, tinidazol, miconazol, eliglustat, rosuvastatina, simvastatina, fenilbutirato de glicerol y troglitazona.
  - **Menores:** levofloxacino.
- **Señales de seguridad en la literatura:** un reporte de íleo grave con infusión de cisplatino y vinblastina en neuroblastoma, y un estudio preclínico que indica que la neurotoxicidad de los agentes antimicrotúbulo depende de los niveles de β-III tubulina.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción tiene un puntaje alto del modelo, pero el respaldo se limita a reportes de caso, un estudio piloto con régimen multifármaco y trabajo preclínico, sin ensayos registrados. Además, faltan los datos de seguridad del prospecto.

<!-- review:begin co-lic-20261105-vinblastine-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, no hay registros vigentes en Colombia y faltan los datos de seguridad del prospecto." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-vinblastine-3 -->

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de INVIMA (advertencias y contraindicaciones), cuya ausencia bloquea el cribado de seguridad.
- Completar los datos del mecanismo de acción desde DrugBank.
- Revisar la evidencia clínica actual del rabdomiosarcoma (guías y ensayos de grupos cooperativos) para determinar el papel real de la vinblastina frente a los esquemas estándar.
- Evaluar la vía regulatoria.
- Analizar por separado el posible interés en otras indicaciones con más evidencia clínica en los datos (por ejemplo, leucemia monocítica, de nivel L3 pero con estudios antiguos y pequeños).

<!-- review:begin co-lic-20261105-vinblastine-4 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Evaluar la vía regulatoria (nuevo registro o importación) dado que los registros actuales están cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-vinblastine-4 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "actualmente cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Actualmente no hay registros vigentes en Colombia; un uso futuro requeriría un nuevo registro o importación bajo un trámite especial" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "no hay registros vigentes en Colombia y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "(nuevo registro o importación) dado que los registros actuales están cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 2 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 2 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

