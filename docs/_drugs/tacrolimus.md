---
layout: default
title: Tacrolimus
parent: Evidencia Alta (L1-L2)
nav_order: 600
evidence_level: L1
indication_count: 2
last_modified_at: 2026-11-24
description: "Tacrolimus: nueva indicación predicha, Dermatitis seborreica (nivel de evidencia L1). Indicación original: No especificada en los registros (el texto de indicación solo indica…"
monitor_inn: "TACROLIMUS"
predicted_indications: ["seborrheic dermatitis", "parapsoriasis"]
---

# Tacrolimus
{: .fs-9 }

Nivel de evidencia: **L1** | Indicaciones predichas: **2** 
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

## Tacrolimus: De Indicación No Especificada (Inmunosupresor) a Dermatitis Seborreica
{: .text-alpha }

## Resumen en Una Frase

Tacrolimus es un inhibidor de la calcineurina cuyo registro sanitario en Colombia no detalla la indicación aprobada (solo figura el nombre del principio activo).
El modelo TxGNN predice que podría ser efectivo para **dermatitis seborreica**,
con **2 ensayos clínicos** (uno de Fase 3 completado) y **20 publicaciones** que actualmente respaldan esta dirección.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No especificada en los registros (el texto de indicación solo indica "Tacrolimus") |
| Nueva Indicación Predicha | Dermatitis seborreica |
| Puntaje de Predicción TxGNN | 0.9926 |
| Nivel de Evidencia | L1 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 20 de 20) |
| Número de Registros Sanitarios | 20 (vigentes: 20) |
| Decisión Recomendada | Proceed with Guardrails |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Tacrolimus (traducción no oficial): «El tacrolimus se une a una proteína intracelular, FKBP-12. A continuación, se forma un complejo de tacrolimus-FKBP-12, calcio, calmodulina y calcineurina (una enzima intracelular ubicua en los mamíferos) y se inhibe la actividad fosfatasa de la calcineurina.» Texto original en inglés: "Tacrolimus binds to an intracellular protein, FKBP-12. A complex of tacrolimus-FKBP-12, calcium, calmodulin, and calcineurin (an ubiquitous mammalian intracellular enzyme) is then formed and the phosphatase activity of calcineurin inhibited." ([DailyMed: Envarsus Xr (tacrolimus) prescribing information, Veloxis Pharmaceuticals, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de2315b0-6344-43ac-9aea-3e3b68d828e7), versión del 2025-02-26; consultado el 2026-11-19). Según el conocimiento farmacológico general, tacrolimus inhibe la calcineurina, lo que bloquea la activación de los linfocitos T dependiente de NFAT y reduce la liberación de citocinas proinflamatorias como la IL-2.

La dermatitis seborreica es una enfermedad inflamatoria crónica de la piel, con recaídas frecuentes, en la que interviene una respuesta inmunitaria frente a la levadura *Malassezia*. Al calmar el componente inflamatorio, un inhibidor de la calcineurina tópico es una alternativa plausible a los corticoides, cuyo uso prolongado tiene efectos adversos. El mismo mecanismo sustenta su uso establecido en la dermatitis atópica.

Cabe señalar que este vínculo mecanístico se basa en conocimiento farmacológico general y no en el registro suministrado. Además, la evidencia corresponde a la formulación **tópica** (ungüento), mientras que los registros colombianos identificados son de formas orales (cápsulas).

---

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT02004860](https://clinicaltrials.gov/study/NCT02004860) | Fase 3 | Completado | 120 | Ungüento de tacrolimus (Protopic) como tratamiento de mantenimiento de la dermatitis seborreica grave en la cara de adultos, para reducir recaídas y uso de corticoides tópicos |
| [NCT01591070](https://clinicaltrials.gov/study/NCT01591070) | Fase 4 | Completado | 104 | Uso proactivo de tacrolimus 0.1% una o dos veces por semana para mantener la remisión de la dermatitis seborreica facial del adulto |

Los diseños detallados y los resultados de estos ensayos no están en los datos compilados y deben verificarse.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [27804089](https://pubmed.ncbi.nlm.nih.gov/27804089/) | 2017 | Revisión sistemática | Am J Clin Dermatol | Revisa los tratamientos tópicos de la dermatitis seborreica facial (antifúngicos, queratolíticos, corticoides) |
| [26512166](https://pubmed.ncbi.nlm.nih.gov/26512166/) | 2015 | Estudio clínico | Ann Dermatol | Terapia de mantenimiento con tacrolimus 0.1% en dermatitis seborreica facial |
| [19222250](https://pubmed.ncbi.nlm.nih.gov/19222250/) | 2009 | Revisión | Am J Clin Dermatol | Los inhibidores tópicos de la calcineurina como alternativa segura a los corticoides en dermatitis seborreica |
| [19213227](https://pubmed.ncbi.nlm.nih.gov/19213227/) | 2009 | Revisión | J Drugs Dermatol | Estado actual y perspectivas terapéuticas de la dermatitis seborreica facial |
| [15461548](https://pubmed.ncbi.nlm.nih.gov/15461548/) | 2004 | Revisión | Expert Opin Pharmacother | Ungüento de tacrolimus en dermatitis atópica y otras enfermedades cutáneas inflamatorias |
| [24171300](https://pubmed.ncbi.nlm.nih.gov/24171300/) | 2013 | Estudio clínico | Ann Parasitol | Comparación de sertaconazol 2% y tacrolimus 0.03% en crema en 60 pacientes con dermatitis seborreica |
| [31476936](https://pubmed.ncbi.nlm.nih.gov/31476936/) | 2019 | Revisión | J Cutan Med Surg | Uso fuera de indicación de inhibidores tópicos de la calcineurina en trastornos dermatológicos |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19943739 | PROGRAF ® SOLUCION INYECTABLE DE 5MG/ML | SOLUCION INYECTABLE | TACROLIMUS | Vigente |
| 19943740 | PROGRAF® CAPSULAS DE 5 MG | CAPSULA DURA | TACROLIMUS | Vigente |
| 19943741 | PROGRAF ® CAPSULAS DE 1 MG | CAPSULA DURA | TACROLIMUS | Vigente |
| 19961660 | CROMUS 0.03 % | UNGUENTO TOPICO | TACROLIMUS | Vigente |
| 19961661 | CROMUS® 0.1% | UNGUENTO TOPICO | TACROLIMUS | Vigente |

Se muestran 5 de 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no provienen del prospecto):** hipertensión, síndrome de QT largo (incluido el familiar) y torsades de pointes, insuficiencia hepática, enfermedad renal, epilepsia, hiperglucemia, diabetes mellitus y cetoacidosis diabética, infecciones (herpes simple, herpes zóster, mononucleosis infecciosa, infección crónica por virus de Epstein-Barr, leucoencefalopatía multifocal progresiva), cáncer y linfomas (incluido el linfoma primario del sistema nervioso central), delirio, síndrome de leucoencefalopatía posterior y anemia aplásica hereditaria. Estas asociaciones se refieren sobre todo al uso sistémico.
- **Interacciones farmacológicas:** se identificaron 100 interacciones. Entre las de nivel **mayor** figuran anfotericina B (incluida la formulación de complejo lipídico), loperamida, mesalazina, omeprazol y balsalazida. Entre las de nivel **moderado** figuran acarbosa, famotidina, rabeprazol, hidrocortisona, triamcinolona, dexametasona, betametasona, budesonida, metformina, pioglitazona, alogliptina, albiglutida, aprepitant y metronidazol.
- **Señal de seguridad en la literatura:** existe un metaanálisis sobre el riesgo de cáncer con inhibidores tópicos de la calcineurina en dermatitis atópica (PMID 36370744), que justifica el monitoreo a largo plazo. Otro estudio describe niveles sistémicos elevados con aplicación oclusiva (PMID 16549924).

---

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Existe un ensayo de Fase 3 completado y un estudio de Fase 4 completado específicamente en dermatitis seborreica con tacrolimus tópico, además de revisiones que respaldan el mecanismo. Sin embargo, solo hay un ensayo de Fase 3 (el nivel L1 asignado exige confirmar la solidez de los resultados).

<!-- review:begin co-lic-20261105-tacrolimus-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Sin embargo, solo hay un ensayo de Fase 3 (el nivel L1 asignado exige confirmar la solidez de los resultados) y en Colombia no hay registros vigentes de tacrolimus tópico." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-tacrolimus-1 -->

**Para avanzar se necesita:**
- Verificar los diseños y resultados de los ensayos NCT02004860 y NCT01591070 (aleatorización, enmascaramiento, desenlaces).
- Obtener el prospecto en INVIMA (advertencias y contraindicaciones) y confirmar la situación regulatoria de una formulación tópica.
- Completar los datos del mecanismo de acción desde DrugBank.
- Definir un plan de monitoreo de seguridad a largo plazo (riesgo de neoplasias, absorción sistémica, infecciones cutáneas).

<!-- review:begin co-lic-20261105-tacrolimus-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Obtener el prospecto en INVIMA (advertencias y contraindicaciones) y confirmar la situación regulatoria de una formulación tópica, ya que los registros colombianos identificados son orales y están cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-tacrolimus-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "y en Colombia no hay registros vigentes de tacrolimus tópico" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "ya que los registros colombianos identificados son orales y están cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Envarsus Xr (tacrolimus) prescribing information, Veloxis Pharmaceuticals, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de2315b0-6344-43ac-9aea-3e3b68d828e7) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

