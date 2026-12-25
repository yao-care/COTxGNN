---
layout: default
title: Misoprostol
parent: Solo Predicción del Modelo (L5)
nav_order: 450
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-25
description: "Misoprostol: nueva indicación predicha, Amenorrea (nivel de evidencia L5). Indicación original: Misoprostol"
monitor_inn: "MISOPROSTOL"
predicted_indications: ["amenorrhea (disease)", "atypical coarctation of aorta"]
---

# Misoprostol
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

## Misoprostol: De Indicación Original (Misoprostol, según registro INVIMA) a Amenorrea
{: .text-alpha }

## Resumen en Una Frase

Misoprostol es un análogo de la prostaglandina E1, registrado en Colombia en tabletas de 200 mcg; el registro sanitario disponible no detalla la indicación aprobada más allá del nombre del fármaco.
El modelo TxGNN predice que podría ser efectivo para **amenorrea**, pero no hay **ensayos clínicos** registrados y las **7 publicaciones** recuperadas tratan sobre terminación del embarazo, sangrado uterino anormal y una complicación del embarazo, no sobre el tratamiento de la amenorrea.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Misoprostol (el registro no especifica una indicación clínica) |
| Nueva Indicación Predicha | Amenorrea |
| Puntaje de Predicción TxGNN | 0.9964 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 3 de 4) |
| Número de Registros Sanitarios | 4 (vigentes: 3) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Los datos compilados para este informe no incluyen el mecanismo de acción detallado. Según la información conocida, misoprostol es un análogo de la prostaglandina E1 que induce contracciones uterinas y maduración cervical. Su uso establecido en la evacuación uterina (aborto retenido, aborto médico temprano combinado con mifepristona) se relaciona con la amenorrea propia del embarazo, no con el tratamiento de la amenorrea como trastorno primario.

La literatura recuperada trata sobre terminación del embarazo, sangrado uterino anormal y una complicación hepática del embarazo, por lo que el vínculo con la amenorrea es indirecto. En esos estudios, la amenorrea aparece como criterio de inclusión (por ejemplo, embarazos de ≤35 días de amenorrea) y no como la condición tratada.

El puntaje alto de TxGNN (0.9964) probablemente refleja la cercanía en la red de conocimiento con condiciones del sistema reproductivo, y no un efecto terapéutico demostrado. Mecanísticamente, misoprostol podría usarse para inducir sangrado por privación o evacuar productos retenidos en amenorreas secundarias de causa gestacional, pero esto no cuenta con respaldo directo.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [27678099](https://pubmed.ncbi.nlm.nih.gov/27678099/) | 2017 | ECA | Reproductive Sciences | 744 mujeres con embarazo ultratemprano (amenorrea ≤35 días): mifepristona en dosis baja con misoprostol autoadministrado para aborto médico; se evaluó eficacia, seguridad y aceptabilidad |
| [25394644](https://pubmed.ncbi.nlm.nih.gov/25394644/) | 2015 | ECA (dosis-respuesta) | Reproductive Sciences | 2500 mujeres con embarazo ultratemprano; mifepristona de 150 a 50 mg seguida de 200 µg de misoprostol oral; criterio principal: aborto completo sin cirugía |
| [26405260](https://pubmed.ncbi.nlm.nih.gov/26405260/) | 2015 | Estudio clínico/cohorte | Human Reproduction | Mifepristona en dosis baja con misoprostol antes de la menstruación esperada para prevenir embarazos no deseados |
| [29974571](https://pubmed.ncbi.nlm.nih.gov/29974571/) | 2018 | Estudio clínico prospectivo | J Obstet Gynaecol Res | Seguridad y eficacia de mifepristona en dosis baja con misoprostol autoadministrado para terminar embarazo temprano |
| [1486304](https://pubmed.ncbi.nlm.nih.gov/1486304/) | 1992 | Revisión | BMJ | Manejo médico del aborto retenido y del embarazo anembrionario |
| [26001691](https://pubmed.ncbi.nlm.nih.gov/26001691/) | 2015 | Revisión | J Obstet Gynaecol Can | Ablación endometrial en el manejo del sangrado uterino anormal |
| [37113350](https://pubmed.ncbi.nlm.nih.gov/37113350/) | 2023 | Reporte de caso | Cureus | Hígado graso agudo del embarazo; la amenorrea aparece solo como síntoma de presentación |

---

<!-- review:begin co-lt-20261225-misoprostol-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Misoprostol como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT04063904](https://clinicaltrials.gov/study/NCT04063904) | Pilot Study of an Ambulatory Medical Abortion Service at 13-18 Weeks of Gestation in Colombia | Phase 4 | Terminated | 16 | Fundacion Orientame | 2019-10-16 – 2021-04-03 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-misoprostol-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19914260 | CYTIL® 200 MCG | TABLETA | MISOPROSTOL | Vigente |
| 20010043 | CYTIL® V 200 MCG | TABLETA VAGINAL | MISOPROSTOL | Vigente |
| 20189624 | MISO-CARE200 MCG TABLETA | TABLETA | MISOPROSTOL | Vigente |
| 20156906 | MISOPROSTOL 200MCG | TABLETA | MISOPROSTOL | Temp. no comerc - Vigente |

Se muestran los 4 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-misoprostol-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Misoprostol los datos contienen 4 registro(s): 3 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA | 2 |
| Forma farmacéutica | TABLETA VAGINAL | 1 |
| Titular del registro | TECNOQUIMICAS S.A. | 1 |
| Titular del registro | TECNOFAR TQ S.A.S. | 1 |
| Titular del registro | DKT COLOMBIA S.A.S. | 1 |
| Descripción ATC | MISOPROSTOL | 3 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 3 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-misoprostol-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no provienen del prospecto)**: el grafo de conocimiento asocia misoprostol con las siguientes condiciones:
  - Cardiovasculares: hipertensión, insuficiencia cardíaca congestiva, infarto de miocardio, trombosis coronaria, accidente cerebrovascular, infarto cerebral, trastornos cerebrovasculares y enfermedad cardiovascular en general.
  - Hepáticas y digestivas: insuficiencia hepática, enfermedad hepática, lesión hepática inducida por fármacos, enfermedad de la vesícula biliar, enfermedad inflamatoria intestinal y úlcera péptica activa.
  - Hematológicas: trastornos de la coagulación, hemoglobinopatías y anemia (incluida la macrocítica).
  - Otras: asma (intrínseco y alérgico), abuso o dependencia de sustancias y meningitis no infecciosa.
- **Interacciones farmacológicas** (se consultaron 100 interacciones; se listan las principales):
  - **Mayor**: dinoprostona (tópica).
  - **Moderada**: óxido de magnesio, hidróxido de magnesio, carbonato de magnesio, magaldrato y quinapril.
  - **Menor**: citrato de sodio, hidróxido de aluminio, carbonato de calcio, bicarbonato de sodio y naproxeno.
  - Los antiácidos con magnesio son los más frecuentes en la lista.
- **Riesgo teratogénico**: misoprostol se asocia con malformaciones congénitas tras exposición intrauterina. Esto es especialmente relevante en cualquier uso en mujeres en edad fértil con amenorrea, donde debe descartarse el embarazo.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción es principalmente computacional: no hay ensayos clínicos y la literatura recuperada no estudia misoprostol como tratamiento de la amenorrea. Además, hay preocupaciones de seguridad, incluida la teratogenicidad.

<!-- review:begin co-lic-20261105-misoprostol-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el único registro sanitario en Colombia está cancelado y hay preocupaciones de seguridad, incluida la teratogenicidad." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-misoprostol-1 -->

**Para avanzar se necesita:**
- Obtener el prospecto de INVIMA para conocer advertencias y contraindicaciones oficiales.
- Completar los datos del mecanismo de acción desde DrugBank.
- Revisar la literatura para identificar estudios que evalúen misoprostol específicamente como tratamiento de la amenorrea.
- Evaluar la viabilidad regulatoria.
- Definir un plan de seguridad que contemple la exclusión del embarazo y los riesgos cardiovasculares y hepáticos señalados.

<!-- review:begin co-lic-20261105-misoprostol-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Evaluar la viabilidad regulatoria, dado que no hay registro vigente en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-misoprostol-2 -->

---

**Nota sobre la segunda predicción (coartación atípica de la aorta):** el puntaje de TxGNN es 0.9930, pero no hay ensayos ni literatura (nivel L5) y no se identifica un mecanismo plausible. La coartación es una anomalía estructural de tratamiento quirúrgico o por cateterismo. La asociación probablemente se debe al uso de alprostadil (PGE1), un fármaco distinto, para mantener el conducto arterioso. Se recomienda **Hold**.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "el único registro sanitario en Colombia está cancelado y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que no hay registro vigente en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 3 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

