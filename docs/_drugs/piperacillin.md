---
layout: default
title: Piperacillin
parent: Solo Predicción del Modelo (L5)
nav_order: 516
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
description: "Piperacillin: nueva indicación predicha, Artritis reumatoide (nivel de evidencia L5). Indicación original: Piperacilina e inhibidor enzimático"
monitor_inn: "piperacillin"
predicted_indications: ["rheumatoid arthritis", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome", "sclerosing cholangitis", "autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome", "brain small vessel disease 1 with or without ocular anomalies", "diabetic nephropathy", "WHIM syndrome"]
---

# Piperacillin
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **8** 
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

## Piperacilina: De Antibiótico con Inhibidor Enzimático a Artritis Reumatoide
{: .text-alpha }

## Resumen en Una Frase

Piperacilina es un antibiótico betalactámico que en Colombia se registró en combinación con un inhibidor enzimático (piperacilina e inhibidor enzimático) para el tratamiento de infecciones bacterianas.
El modelo TxGNN predice que podría ser efectivo para **artritis reumatoide**, pero **no hay ensayos clínicos** y las **15 publicaciones** recuperadas son en su mayoría reportes de caso donde la artritis reumatoide aparece solo como enfermedad concomitante, por lo que no respaldan realmente esta dirección.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Piperacilina e inhibidor enzimático |
| Nueva Indicación Predicha | Artritis reumatoide |
| Puntaje de Predicción TxGNN | 0.9994 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Piperacillin es (traducción no oficial): «Inhibidor de las proteínas bacterianas de unión a penicilina». Texto original en inglés: "Bacterial penicillin-binding protein inhibitor" ([ChEMBL CHEMBL1200820 (piperacillin sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200820), CC BY-SA 3.0; consultado el 2026-12-01). Según la información conocida, piperacilina es una penicilina de espectro amplio (betalactámico) que inhibe la síntesis de la pared celular bacteriana. Su eficacia está establecida en infecciones bacterianas, no en enfermedades autoinmunes.

El análisis de la relación entre la indicación original y la nueva **no encuentra un vínculo mecanístico creíble**. Piperacilina no tiene actividad antiinflamatoria ni inmunomoduladora conocida relevante para la artritis reumatoide. El puntaje alto de TxGNN (0,9994) parece ser un artefacto del modelo TxGNN (aprendizaje profundo) y no una señal biológica.

La literatura recuperada menciona la artritis reumatoide solo como comorbilidad en pacientes que recibieron piperacilina/tazobactam por infecciones o eventos adversos (por ejemplo, pancitopenia por metotrexato en pacientes con AR). Esto no constituye evidencia de eficacia.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Se muestran las publicaciones más relevantes. Todas son reportes de caso, cohortes o revisiones en las que la artritis reumatoide es un contexto clínico y no el objetivo del tratamiento con piperacilina.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [41257433](https://pubmed.ncbi.nlm.nih.gov/41257433/) | 2026 | Cohorte (modelo predictivo) | Br J Clin Pharmacol | Modelo para predecir eosinofilia inducida por ampicilina/sulbactam o piperacilina/tazobactam |
| [33987340](https://pubmed.ncbi.nlm.nih.gov/33987340/) | 2021 | Cohorte | Ann Transl Med | Prevalencia y características de la lesión hepática inducida por antibióticos |
| [38343452](https://pubmed.ncbi.nlm.nih.gov/38343452/) | 2024 | Reporte de caso | Proc (Baylor Univ Med Cent) | Pancitopenia por metotrexato en dosis bajas en paciente con AR, tratada con leucovorina |
| [34178513](https://pubmed.ncbi.nlm.nih.gov/34178513/) | 2021 | Reporte de caso | Cureus | Pancitopenia por metotrexato en dosis bajas en AR |
| [37599303](https://pubmed.ncbi.nlm.nih.gov/37599303/) | 2023 | Reporte de caso | Orthopadie (Heidelberg) | Infección por *Haemophilus influenzae* en prótesis de rodilla en paciente con AR tratada con piperacilina/tazobactam por neumonía |
| [41268563](https://pubmed.ncbi.nlm.nih.gov/41268563/) | 2025 | Reporte de caso | Front Immunol | Erisipela ampollosa atípica por *E. coli* en paciente inmunosuprimida con AR de 20 años |
| [40119266](https://pubmed.ncbi.nlm.nih.gov/40119266/) | 2025 | Reporte de caso/Revisión | BMC Infect Dis | Choque séptico por *Edwardsiella tarda* resistente |
| [36945293](https://pubmed.ncbi.nlm.nih.gov/36945293/) | 2023 | Reporte de caso | Cureus | Derrames pleurales recurrentes en paciente con AR en remisión durante nueve años |
| [22605835](https://pubmed.ncbi.nlm.nih.gov/22605835/) | 2012 | Reporte de caso | BMJ Case Rep | Pericarditis purulenta en paciente con AR tratada con etanercept; se inició piperacilina-tazobactam empírica |
| [1921823](https://pubmed.ncbi.nlm.nih.gov/1921823/) | 1991 | Reporte de caso | Med J Aust | Pancitopenia tras sobredosis accidental de metotrexato en AR |

---

<!-- review:begin co-lt-20261225-piperacillin-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Piperacillin como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT03891433](https://clinicaltrials.gov/study/NCT03891433) | Piperacillin/Tazobactam Versus Carbapenems in Non-bacteremic UTI Due to -ESBL-producing Enterobacteriaceae | Phase 4 | Suspended | 198 | Universidad del Norte´s Hospital | 2019-04-01 – 2026-04-01 |
| [NCT02735707](https://clinicaltrials.gov/study/NCT02735707) | Randomized, Embedded, Multifactorial Adaptive Platform Trial for Community- Acquired Pneumonia | Phase 3 | Recruiting | 20000 | Universidad de La Sabana | 2016-04-11 – 2029-02 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 2 registros; la tabla muestra 2, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-piperacillin-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20089767 | AUROTAZ-P 4.5 G | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | PIPERACILINA E INHIBIDOR ENZIMATICO | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-piperacillin-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Piperacillin los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | 1 |
| Titular del registro | EUGIA PHARMA SPECIALITIES LIMITED | 1 |
| Descripción ATC | PIPERACILINA E INHIBIDOR ENZIMATICO | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-piperacillin-1 -->

## Consideraciones de Seguridad

**Interacciones Farmacológicas**: se identificaron 81 interacciones en total. Las principales por nivel de gravedad:
- **Mayor**: vancomicina.
- **Moderada**: doxiciclina, tetraciclina, minociclina, kanamicina, estreptomicina y picosulfato.
- **Menor**: claritromicina.

Para el resto de las interacciones listadas el nivel de gravedad no está definido.

Se debe consultar el prospecto para advertencias y contraindicaciones.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción es solo computacional (nivel L5): no hay ensayos clínicos ni estudios que evalúen piperacilina como tratamiento de la artritis reumatoide, y no existe un vínculo mecanístico plausible. Las otras ocho indicaciones predichas también carecen de respaldo mecanístico y de evidencia.

<!-- review:begin co-lic-20261105-piperacillin-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el único registro sanitario en Colombia está cancelado. Las otras ocho indicaciones predichas también carecen de respaldo mecanístico y de evidencia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-piperacillin-1 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción y una justificación biológica verosímil para la artritis reumatoide.
- Estudios preclínicos que muestren un efecto inmunomodulador o antiinflamatorio.
- Revisar el prospecto aprobado por INVIMA para completar advertencias y contraindicaciones.
- Aclarar la situación regulatoria.

<!-- review:begin co-lic-20261105-piperacillin-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar la situación regulatoria, dado que el único registro está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-piperacillin-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Además, el único registro sanitario en Colombia está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que el único registro está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL1200820 (piperacillin sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200820) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 2 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

