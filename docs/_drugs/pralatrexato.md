---
layout: default
title: Pralatrexato
parent: Solo Predicción del Modelo (L5)
nav_order: 677
evidence_level: L5
indication_count: 10
drugbank_id: DB06813
monitor_inn: "Pralatrexate"
predicted_indications: ["pleural adenomatoid tumor", "relapsing-remitting multiple sclerosis", "pleural biphasic mesothelioma", "pleural epithelioid mesothelioma", "lymphohistiocytoid mesothelioma", "pericardium cancer", "pleural sarcomatoid mesothelioma", "malignant peritoneal mesothelioma", "well differentiated papillary mesothelioma", "pleural mesothelioma"]
last_modified_at: 2026-12-22
description: "Pralatrexato: nueva indicación predicha, Tumor adenomatoide pleural (pleural adenomatoid tumor) (nivel de evidencia L5). Indicación original: PRALATREXATO"
---

# Pralatrexato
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

## Pralatrexato: Tumor adenomatoide pleural (pleural adenomatoid tumor)
{: .text-alpha }

## Resumen en Una Frase

Pralatrexato es un antifolato que inhibe la enzima dihidrofolato reductasa (DHFR) y es captado por las células a través del transportador de folato reducido (RFC-1).
El modelo TxGNN predice que podría ser efectivo para **tumor adenomatoide pleural (pleural adenomatoid tumor)**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden directamente esta indicación.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | PRALATREXATO |
| Nueva Indicación Predicha | Tumor adenomatoide pleural (pleural adenomatoid tumor) |
| Puntaje de Predicción TxGNN | 0.9991 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Pralatrexato (traducción no oficial): «El pralatrexato es un inhibidor metabólico análogo del folato que inhibe de forma competitiva la dihidrofolato reductasa. También es un inhibidor competitivo de la poliglutamilación por la enzima folilpoliglutamil sintetasa. Esta inhibición produce la depleción de timidina y de otras moléculas biológicas cuya síntesis depende de la transferencia de un carbono.» Texto original en inglés: "Pralatrexate is a folate analog metabolic inhibitor that competitively inhibits dihydrofolate reductase. It is also a competitive inhibitor for polyglutamylation by the enzyme folylpolyglutamyl synthetase. This inhibition results in the depletion of thymidine and other biological molecules the synthesis of which depends on single carbon transfer." ([DailyMed: Folotyn (pralatrexate) prescribing information, Acrotech Biopharma Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9f3d9c4d-9386-4451-b712-0fbdc5478d8f), versión del 2026-09-16; consultado el 2026-12-21). Según la información conocida, pralatrexato es un análogo del folato que inhibe la DHFR y entra a la célula por RFC-1. Esto bloquea la síntesis de ADN y frena la proliferación de células tumorales.

El vínculo mecanístico plausible sería una actividad antiproliferativa en tumores derivados del mesotelio. Sin embargo, los tumores adenomatoides son típicamente benignos, por lo que el uso de un antifolato citotóxico está poco justificado.

Por lo tanto, la predicción se apoya solo en el puntaje del modelo. No existe evidencia clínica ni bibliográfica que la sustente, y el perfil de toxicidad del fármaco (mucositis, mielosupresión) pesaría en contra en una lesión de bajo potencial maligno.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para esta indicación.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20055048 | DIFOLTA 20 MG/ML SOLUCION PARA INFUSION | SOLUCION INYECTABLE | PRALATREXATO | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Citotóxico convencional (antifolato) |
| Riesgo de Mielosupresión | Consultar las advertencias y precauciones del prospecto (la mielosupresión es un efecto esperado en esta clase) |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Hemograma con diferencial, función hepática y renal, y vigilancia de mucositis |
| Protección en Manejo | Debe seguir las regulaciones de manejo de fármacos citotóxicos |

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad. En los datos compilados no se encontraron interacciones farmacológicas registradas.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción no tiene ningún ensayo clínico ni publicación que la respalde (nivel L5). Además, los tumores adenomatoides suelen ser benignos, y la toxicidad de un antifolato citotóxico hace poco favorable la relación beneficio-riesgo.

**Para avanzar se necesita:**
- Evidencia directa (preclínica o clínica) en tumor adenomatoide pleural
- Datos detallados del mecanismo de acción
- Información de seguridad del prospecto aprobado por INVIMA (advertencias y contraindicaciones)
- Revisión de si otras predicciones del mismo grupo (mesoteliomas) tienen una justificación más sólida antes de priorizar recursos

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Folotyn (pralatrexate) prescribing information, Acrotech Biopharma Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9f3d9c4d-9386-4451-b712-0fbdc5478d8f) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Folotyn (pralatrexate) prescribing information, Acrotech Biopharma Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9f3d9c4d-9386-4451-b712-0fbdc5478d8f) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

