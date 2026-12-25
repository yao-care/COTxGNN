---
layout: default
title: Omeprazole
parent: Solo Predicción del Modelo (L5)
nav_order: 485
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-23
monitor_inn: "Omeprazole"
predicted_indications: ["duodenal obstruction"]
description: "Omeprazole: nueva indicación predicha, Duodenal obstruction (nivel de evidencia L5). Indicación original: OMEPRAZOL"
---

# Omeprazole
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **1** 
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

## Omeprazole: Duodenal obstruction
{: .text-alpha }

## Resumen en Una Frase

Omeprazol es un inhibidor de la bomba de protones que suprime la secreción de ácido gástrico; en sus registros sanitarios colombianos figura únicamente con el nombre del principio activo como indicación.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | OMEPRAZOL |
| Nueva Indicación Predicha | Duodenal obstruction |
| Puntaje de Predicción TxGNN | 0.9964 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 15) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Omeprazole (traducción no oficial): «El omeprazol pertenece a una clase de compuestos antisecretores, los bencimidazoles sustituidos, que suprimen la secreción de ácido gástrico mediante la inhibición específica del sistema enzimático H + /K + ATPasa en la superficie secretora de la célula parietal gástrica. Dado que este sistema enzimático se considera la bomba de ácido (protones) de la mucosa gástrica, el omeprazol se ha caracterizado como un inhibidor de la bomba de ácido gástrico, en el sentido de que bloquea el paso final de la producción de ácido.» Texto original en inglés: "Omeprazole belongs to a class of antisecretory compounds, the substituted benzimidazoles, that suppress gastric acid secretion by specific inhibition of the H + /K + ATPase enzyme system at the secretory surface of the gastric parietal cell. Because this enzyme system is regarded as the acid (proton) pump within the gastric mucosa, omeprazole has been characterized as a gastric acid-pump inhibitor, in that it blocks the final step of acid production." ([DailyMed: Prilosec (omeprazole magnesium) prescribing information, Covis Pharma US, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6761f84-53ac-4745-a8c8-1e5427d7e179), versión del 2024-03-19; consultado el 2026-11-19). Según la información conocida, omeprazol inhibe la bomba de protones gástrica (H+/K+ ATPasa, codificada por el gen ATP4A), y su eficacia en enfermedades relacionadas con el exceso de ácido, como el reflujo gastroesofágico, está bien establecida.

El reflujo duodenogástrico consiste en el paso de bilis y jugo pancreático del duodeno al estómago. Su causa principal no es el ácido, por lo que suprimir el ácido no ataca directamente el origen del problema. Aun así, omeprazol podría aliviar síntomas y lesiones de la mucosa asociados al ácido en cuadros de reflujo mixto, como el esófago de Barrett. Algunos estudios clínicos pequeños evaluaron su efecto sobre el reflujo biliar en ese contexto.

Hay además una señal de precaución. Estudios preclínicos en ratas (PMID 10389684 y 8943968) sugieren que el bloqueo ácido, en presencia de reflujo duodenogástrico, podría estimular el crecimiento de la mucosa y favorecer la carcinogénesis gástrica. El puntaje TxGNN es una predicción computacional y no sustituye la evidencia clínica.

---

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT02685150](https://clinicaltrials.gov/study/NCT02685150) | No aplica | Completado | 157 | Imagen endoscópica trimodal para distinguir dispepsia funcional de enfermedad por reflujo (ácido o biliar). Es un estudio diagnóstico que no evalúa omeprazol; relevancia solo contextual. |

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [10994616](https://pubmed.ncbi.nlm.nih.gov/10994616/) | 2000 | Estudio clínico | Scand J Gastroenterol | Efecto de omeprazol sobre el reflujo duodenogástrico antral en esófago de Barrett. |
| [9824338](https://pubmed.ncbi.nlm.nih.gov/9824338/) | 1998 | Estudio clínico | Gut | Efecto de omeprazol 20 mg dos veces al día sobre el reflujo biliar duodenogástrico y gastroesofágico en esófago de Barrett. |
| [16641575](https://pubmed.ncbi.nlm.nih.gov/16641575/) | 2006 | Estudio prospectivo | J Pediatr Gastroenterol Nutr | Resultados de omeprazol en reflujo biliar esofágico en niños. |
| [12836018](https://pubmed.ncbi.nlm.nih.gov/12836018/) | 2003 | Serie de casos | Eur J Pediatr | Reflujo duodenogástrico primario en seis niños y adolescentes, con síntomas que no respondían a antiácidos. |
| [18679668](https://pubmed.ncbi.nlm.nih.gov/18679668/) | 2008 | Revisión | Eur J Clin Pharmacol | Actualización del uso clínico y la farmacocinética de los inhibidores de la bomba de protones. |
| [8076761](https://pubmed.ncbi.nlm.nih.gov/8076761/) | 1994 | Estudio clínico | Gastroenterology | Relación entre pH, reflujo duodenogastroesofágico y esófago de Barrett. |
| [33027361](https://pubmed.ncbi.nlm.nih.gov/33027361/) | 2020 | Estudio animal | Acta Cir Bras | Omeprazol y adenocarcinoma gástrico en ratas con reflujo duodenogástrico; se investiga un posible efecto protector. |
| [10389684](https://pubmed.ncbi.nlm.nih.gov/10389684/) | 1999 | Estudio animal | Dig Dis Sci | El bloqueo ácido con omeprazol promovió la carcinogénesis gástrica inducida por reflujo duodenogástrico. |
| [8943968](https://pubmed.ncbi.nlm.nih.gov/8943968/) | 1996 | Estudio animal | Dig Dis Sci | El reflujo duodenogástrico estimula el crecimiento de la mucosa, potenciado por el bloqueo ácido. |

---

<!-- review:begin co-lt-20261225-omeprazole-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Omeprazole como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT00141102](https://clinicaltrials.gov/study/NCT00141102) | Study Of Celecoxib Or Diclofenac And Omeprazole For Gastrointestinal (GI) Safety In High GI Risk Patients With Arthritis | Phase 4 | Completed | 4484 | Pfizer Investigational Site | 2005-10 – 2009-05 |
| [NCT01661101](https://clinicaltrials.gov/study/NCT01661101) | Management of Myocardial Injury After Noncardiac Surgery Trial | Phase 3 | Completed | 1754 | Clinica Foscal · Fundacion Cardioinfantil - Instituto de Cardiologia | 2013-01 – 2018-03-01 |
| [NCT00719420](https://clinicaltrials.gov/study/NCT00719420) | Clarithromycin, Amoxicillin, and Metronidazole Based Regimens to Treat Helicobacter Pylori Infections in Colombia | Phase 3 | Completed | 151 | Universidad del Valle | 2006-04 – 2007-02 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 3 registros; la tabla muestra 3, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-omeprazole-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19922566 | OMEPRAZOL 40 MG | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | OMEPRAZOL | Vigente |
| 19989805 | SUMICETRON® 40 MG | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | OMEPRAZOL | Vigente |
| 20044344 | K- DELPRAZOL® | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | OMEPRAZOL | Vigente |
| 20056433 | ULCEPAR® 20 MG | CAPSULA DURA | OMEPRAZOL | Vigente |
| 20066112 | OMEPRAZOL 40 MG | CAPSULA DURA | OMEPRAZOL | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-omeprazole-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Omeprazole los datos contienen 20 registro(s): 15 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | CAPSULA DURA | 9 |
| Forma farmacéutica | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | 5 |
| Forma farmacéutica | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | 1 |
| Titular del registro | VITALIS S.A.C.I. | 1 |
| Titular del registro | BLAU FARMACEUTICA COLOMBIA S.A.S | 1 |
| Titular del registro | LABORATORIOS DELTA S.A.S | 1 |
| Titular del registro | PATMAR S.A. | 1 |
| Titular del registro | COLMED LTDA | 1 |
| Titular del registro | GLOBAL INTERNATIONAL MEDICINE S.A.S. GIMED S.A.S. | 1 |
| Titular del registro | otros 9 valor(es) | 9 |
| Descripción ATC | OMEPRAZOL | 15 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 15 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-omeprazole-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no provienen del prospecto):** insuficiencia hepática, enfermedad hepática, enfermedad de la vesícula biliar, insuficiencia cardíaca congestiva, osteoporosis, osteoporosis posmenopáusica, fractura ósea y gastritis atrófica crónica.
- **Interacciones y dianas farmacológicas:** se identificaron 2 registros de farmacología, con la bomba de protones gástrica (ATP4A) y el canal de cloruro ClC-2 (CLCN2). Corresponden a dianas moleculares y no a interacciones medicamentosas clínicas con nivel de gravedad.
- **Señal preclínica:** en modelos de rata, el bloqueo ácido con omeprazol potenció el crecimiento de la mucosa y la carcinogénesis en presencia de reflujo duodenogástrico.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No hay ensayos que prueben omeprazol en reflujo duodenogástrico. La evidencia se limita a estudios pequeños en esófago de Barrett y a modelos animales que sugieren un posible riesgo. Además, el mecanismo del fármaco (supresión ácida) no aborda la causa principal del reflujo biliar.

<!-- review:begin co-lic-20261105-omeprazole-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el mecanismo del fármaco (supresión ácida) no aborda la causa principal del reflujo biliar, y actualmente no hay registros sanitarios vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-omeprazole-1 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción y análisis de su vínculo mecanístico con la nueva indicación.
- Ensayos clínicos controlados que evalúen omeprazol en reflujo duodenogástrico, con desenlaces de síntomas y exposición biliar.
- Evaluación de la señal de carcinogénesis observada en modelos animales.
- Obtener y revisar el prospecto de INVIMA para completar el tamizaje de seguridad.
- Aclarar la situación regulatoria.

<!-- review:begin co-lic-20261105-omeprazole-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar la situación regulatoria, ya que los dos registros sanitarios están cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-omeprazole-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "y actualmente no hay registros sanitarios vigentes en Colombia" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "ya que los dos registros sanitarios están cancelados" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Prilosec (omeprazole magnesium) prescribing information, Covis Pharma US, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6761f84-53ac-4745-a8c8-1e5427d7e179) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 15 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 3 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

