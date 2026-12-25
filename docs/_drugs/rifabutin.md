---
layout: default
title: Rifabutin
parent: Solo Predicción del Modelo (L5)
nav_order: 557
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "rifabutin"
predicted_indications: ["HIV infectious disease", "multiple endocrine neoplasia", "sclerosing cholangitis", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "conjunctivitis", "leprosy", "endocarditis", "pneumocystosis", "feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection"]
description: "Rifabutin: nueva indicación predicha, Infección por VIH (HIV infectious disease) (nivel de evidencia L5). Indicación original: RIFABUTIN"
---

# Rifabutin
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **10** 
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

## Rifabutin: Infección por VIH (HIV infectious disease)
{: .text-alpha }

## Resumen en Una Frase

Rifabutina es un antibiótico antimicobacteriano de la familia de las rifamicinas que inhibe la ARN polimerasa bacteriana.
El modelo TxGNN predice que podría ser útil para **Infección por VIH (HIV infectious disease)**, pero los estudios disponibles tratan tuberculosis o complejo *Mycobacterium avium* en personas con VIH, o interacciones con antirretrovirales; ninguno trata la infección por VIH en sí, por lo que el nivel de evidencia es **L5**.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | RIFABUTIN |
| Nueva Indicación Predicha | Infección por VIH (HIV infectious disease) |
| Puntaje de Predicción TxGNN | 0.9988 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Rifabutin (traducción no oficial): «La rifabutina inhibe la ARN polimerasa dependiente de ADN en cepas sensibles de Escherichia coli y Bacillus subtilis, pero no en células de mamíferos. En cepas resistentes de E. coli, la rifabutina, al igual que la rifampicina, no inhibió esta enzima.» Texto original en inglés: "Rifabutin inhibits DNA-dependent RNA polymerase in susceptible strains of Escherichia coli and Bacillus subtilis but not in mammalian cells. In resistant strains of E. coli, rifabutin, like rifampin, did not inhibit this enzyme." ([DailyMed: rifabutin prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=25a60937-cbbe-4a50-994f-2ce15203f589), versión del 2026-09-01; consultado el 2026-11-19). Según la información conocida, la rifabutina es una rifamicina que inhibe la ARN polimerasa dependiente de ADN de las bacterias (rpoB). No es un fármaco antiviral y no actúa sobre el VIH.

Su relevancia en este contexto es indirecta: se usa en infecciones oportunistas asociadas al VIH, como la profilaxis y el tratamiento del complejo *Mycobacterium avium* y la coinfección tuberculosis/VIH. Allí se prefiere a la rifampicina porque induce menos la CYP3A y es más compatible con los inhibidores de proteasa.

Por lo tanto, la señal del modelo probablemente refleja la cercanía entre la rifabutina y la enfermedad por VIH en la literatura, y no un efecto sobre el virus. Requiere ajuste de dosis con inhibidores de proteasa (p. ej., lopinavir/ritonavir, indinavir) y hay riesgo de interacción con cabotegravir y rilpivirina de acción prolongada.

## Evidencia de Ensayos Clínicos

Ningún ensayo evalúa la rifabutina como tratamiento de la infección por VIH. Se muestran los más relevantes, que abordan infecciones oportunistas o interacciones farmacológicas en pacientes con VIH.

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00002101](https://clinicaltrials.gov/study/NCT00002101) | Fase 3 | Completado | 450 | Claritromicina/etambutol con rifabutina (dos dosis) o placebo en bacteriemia por MAC en sida |
| [NCT00001047](https://clinicaltrials.gov/study/NCT00001047) | Fase 3 | Completado | 400 | Cuatro regímenes para enfermedad diseminada por MAC en sida, con rifabutina o clofazimina |
| [NCT00001995](https://clinicaltrials.gov/study/NCT00001995) | N/A | Completado | 200 | Régimen con rifabutina frente a bacteriemia por MAC en sida, doble ciego |
| [NCT00001058](https://clinicaltrials.gov/study/NCT00001058) | Fase 2 | Completado | 246 | Tres regímenes con claritromicina para MAC diseminado en sida |
| [NCT00651066](https://clinicaltrials.gov/study/NCT00651066) | Fase 2 | Completado | 47 | Farmacocinética de rifabutina con antirretrovirales en tuberculosis/VIH en Vietnam |
| [NCT00640887](https://clinicaltrials.gov/study/NCT00640887) | Fase 2 | Completado | 48 | Farmacocinética de rifabutina con antirretrovirales en tuberculosis/VIH en Sudáfrica |
| [NCT00001023](https://clinicaltrials.gov/study/NCT00001023) | N/A | Completado | 91 | Seguridad y farmacocinética de rifabutina con claritromicina o azitromicina en VIH |
| [NCT00000877](https://clinicaltrials.gov/study/NCT00000877) | Fase 1 | Completado | 31 | Interacción farmacocinética entre indinavir y rifabutina |
| [NCT00810446](https://clinicaltrials.gov/study/NCT00810446) | N/D | Completado | 72 | Vigilancia poscomercialización en pacientes con VIH |
| [NCT00001030](https://clinicaltrials.gov/study/NCT00001030) | Fase 3 | Completado | 1100 | Prevención de MAC con claritromicina, rifabutina o ambas en VIH con CD4 ≤100 |

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [33740465](https://pubmed.ncbi.nlm.nih.gov/33740465/) | 2021 | ECA | Lancet Respir Med | Terapias adyuvantes dirigidas al huésped en tuberculosis pulmonar |
| [33294914](https://pubmed.ncbi.nlm.nih.gov/33294914/) | 2021 | Cohorte | J Antimicrob Chemother | Farmacocinética y seguridad de rifabutina en niños con tuberculosis/VIH que reciben lopinavir/ritonavir |
| [31139825](https://pubmed.ncbi.nlm.nih.gov/31139825/) | 2019 | Cohorte | J Antimicrob Chemother | Seguridad y eficacia de rifabutina en niños con tuberculosis/VIH; se describió neutropenia |
| [21819645](https://pubmed.ncbi.nlm.nih.gov/21819645/) | 2012 | Revisión | Int J Tuberc Lung Dis | Uso de rifabutina junto con inhibidores de proteasa frente a rifampicina |
| [17181373](https://pubmed.ncbi.nlm.nih.gov/17181373/) | 2006 | Revisión | Drugs | Enfoque terapéutico práctico de la coinfección tuberculosis/VIH |
| [36377436](https://pubmed.ncbi.nlm.nih.gov/36377436/) | 2023 | Revisión (modelado) | Clin Infect Dis | Manejo de interacciones de cabotegravir y rilpivirina de acción prolongada con inductores como rifabutina |
| [9093233](https://pubmed.ncbi.nlm.nih.gov/9093233/) | 1997 | Revisión | Med Clin North Am | Infecciones por micobacterias no tuberculosas, con MAC como infección frecuente en sida |
| [21418688](https://pubmed.ncbi.nlm.nih.gov/21418688/) | 2010 | Revisión | BMJ Clin Evid | Profilaxis primaria y secundaria de infecciones oportunistas en VIH |

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20155669 | RIFBUTIN® 150 MG CAPSULAS | CAPSULA DURA | RIFABUTIN | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-rifabutin-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Rifabutin los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | CAPSULA DURA | 1 |
| Titular del registro | VESALIUS PHARMA S.A.S. | 1 |
| Descripción ATC | RIFABUTIN | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-rifabutin-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se registran 163 interacciones. Destaca una de nivel mayor con eliglustat. La mayoría son de nivel moderado, por ejemplo con doxiciclina, claritromicina, metronidazol, dexametasona, hidrocortisona, morfina, pioglitazona y aprepitant. Con dolasetrón la interacción es menor.
- **Condiciones de riesgo registradas para el fármaco**: trombocitopenia, neutropenia, agranulocitosis, colitis por *Clostridium difficile* y enterocolitis necrosante perinatal. En niños con tuberculosis/VIH tratados con rifabutina e inhibidores de proteasa se ha descrito neutropenia.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Aunque el puntaje del modelo es alto, ningún estudio evalúa la rifabutina como tratamiento de la infección por VIH. La evidencia corresponde a infecciones oportunistas (MAC, tuberculosis) en personas con VIH y a interacciones con antirretrovirales, y la rifabutina no tiene mecanismo antiviral.

**Para avanzar se necesita:**
- Evidencia que evalúe directamente la infección por VIH como enfermedad objetivo, o replantear la pregunta hacia las infecciones micobacterianas asociadas al VIH.
- Datos del prospecto sobre advertencias y contraindicaciones, que no están disponibles en los datos compilados.
- Información detallada del mecanismo de acción.
- Plan de manejo de interacciones con antirretrovirales y de monitoreo hematológico.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: rifabutin prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=25a60937-cbbe-4a50-994f-2ce15203f589) |
| 2026-12-22 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Ya no aparece tras regenerar el informe (2026-12-22: Informe regenerado el 2026-12-22; la frase original ya no figura en la página.; antes: Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente) | [DailyMed: rifabutin prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=25a60937-cbbe-4a50-994f-2ce15203f589) |
| 2026-12-22 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Ya no aparece tras regenerar el informe (2026-12-22: Informe regenerado el 2026-12-22; la frase original ya no figura en la página.; antes: Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente) | [DailyMed: rifabutin prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=25a60937-cbbe-4a50-994f-2ce15203f589) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

