---
layout: default
title: Prednisolona
parent: Evidencia Alta (L1-L2)
nav_order: 682
evidence_level: L1
indication_count: 9
drugbank_id: DB00860
monitor_inn: "Prednisolone"
predicted_indications: ["alopecia areata", "alopecia mucinosa", "telogen effluvium", "Quinquaud's folliculitis decalvans", "alopecia antibody deficiency", "hereditary hypotrichosis with recurrent skin vesicles", "alopecia-intellectual disability-hypergonadotropic hypogonadism syndrome", "atrichia with papular lesions", "prolapse of lacrimal gland"]
last_modified_at: 2026-12-22
description: "Prednisolona: nueva indicación predicha, Alopecia areata (nivel de evidencia L1). Indicación original: PREDNISOLONA"
---

# Prednisolona
{: .fs-9 }

Nivel de evidencia: **L1** | Indicaciones predichas: **9** 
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

## Prednisolona: Alopecia areata
{: .text-alpha }

## Resumen en Una Frase

Prednisolona es un glucocorticoide sistémico y tópico oftálmico con efectos antiinflamatorios e inmunosupresores.
El modelo TxGNN predice que podría ser efectivo para **alopecia areata (alopecia areata)**,
con **0 ensayos clínicos registrados** y **20 publicaciones** que actualmente respaldan esta dirección, incluidas una red de metaanálisis, revisiones sistemáticas y un ensayo aleatorizado controlado con placebo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | PREDNISOLONA; PREDNISOLONA Y MIDRI TICOS; FENILEFRINA COMBINACIONES |
| Nueva Indicación Predicha | Alopecia areata |
| Puntaje de Predicción TxGNN | 0.9999 |
| Nivel de Evidencia | L1 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 17) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Proceed with Guardrails |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Prednisolona (traducción no oficial): «La prednisolona es un fármaco esteroide corticosuprarrenal sintético con propiedades predominantemente glucocorticoides. Algunas de estas propiedades reproducen las acciones fisiológicas de los glucocorticosteroides endógenos, pero otras no reflejan necesariamente ninguna de las funciones normales de las hormonas suprarrenales; solo se observan tras la administración de dosis terapéuticas elevadas del fármaco.» Texto original en inglés: "Prednisolone is a synthetic adrenocortical steroid drug with predominantly glucocorticoid properties. Some of these properties reproduce the physiological actions of endogenous glucocorticosteroids, but others do not necessarily reflect any of the adrenal hormones' normal functions; they are seen only after administration of large therapeutic doses of the drug." ([DailyMed: Orapred Odt (prednisolone sodium phosphate) prescribing information, Advanz Pharma (US) Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e379543-c4cf-4e72-953b-db15b7f0c2a1), versión del 2025-06-03; consultado el 2026-12-21). Según la información conocida, la prednisolona es un glucocorticoide con efectos antiinflamatorios e inmunosupresores amplios, entre ellos la supresión de la activación de los linfocitos T y de las citocinas proinflamatorias.

La alopecia areata es una enfermedad autoinmune en la que los linfocitos T atacan el folículo piloso. Un fármaco que reduce la activación de estas células puede, de forma plausible, disminuir el ataque inmunitario sobre el folículo. Un estudio de la literatura compilada también explora la reducción del factor de necrosis tumoral alfa como posible mecanismo de los esteroides en pulsos orales.

El beneficio clínico está documentado, pero la recaída tras suspender el tratamiento y la toxicidad acumulada de los corticosteroides (aumento de peso, pérdida ósea, efectos sobre glucosa y presión arterial, supresión del eje hipotálamo-hipófisis-suprarrenal) limitan su uso prolongado.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [15692475](https://pubmed.ncbi.nlm.nih.gov/15692475/) | 2005 | ECA | J Am Acad Dermatol | Prednisolona oral en pulsos frente a placebo en alopecia areata; primer estudio aleatorizado y controlado con placebo en esta indicación |
| [37870096](https://pubmed.ncbi.nlm.nih.gov/37870096/) | 2023 | Metaanálisis en red | Cochrane Database Syst Rev | Comparación de tratamientos para alopecia areata (inmunosupresores, estimulantes del crecimiento e inmunoterapia de contacto) |
| [30191561](https://pubmed.ncbi.nlm.nih.gov/30191561/) | 2019 | Revisión sistemática | Australas J Dermatol | Evaluación de la evidencia de los tratamientos sistémicos en alopecia areata, totalis y universalis |
| [37992355](https://pubmed.ncbi.nlm.nih.gov/37992355/) | 2023 | Revisión | Dermatol Pract Concept | Eficacia, recaídas y efectos adversos de los pulsos de corticosteroides |
| [36461625](https://pubmed.ncbi.nlm.nih.gov/36461625/) | 2023 | Revisión | Pediatr Dermatol | Dosis y administración de pulsos de corticosteroides en niños con alopecia areata |
| [28140540](https://pubmed.ncbi.nlm.nih.gov/28140540/) | 2017 | Cohorte | J Dtsch Dermatol Ges | Corticosteroides sistémicos secuenciales en dosis alta y baja en alopecia areata infantil grave; la recaída tras suspender es frecuente |
| [21572877](https://pubmed.ncbi.nlm.nih.gov/21572877/) | 2009 | Estudio clínico | Dermatoendocrinology | Pulsos de prednisolona en dosis media; eficaz en etapas tempranas, con efectos adversos que pueden obligar a suspender |
| [26179196](https://pubmed.ncbi.nlm.nih.gov/26179196/) | 2015 | Seguimiento a largo plazo | Dermatol Ther | Pulsos orales combinados con corticosteroide tópico en 65 niños y adolescentes con alopecia areata grave |
| [32779249](https://pubmed.ncbi.nlm.nih.gov/32779249/) | 2020 | Estudio retrospectivo | J Eur Acad Dermatol Venereol | Tasas de continuación de azatioprina, metotrexato y ciclosporina como ahorradores de esteroides en 138 pacientes |
| [30294905](https://pubmed.ncbi.nlm.nih.gov/30294905/) | 2019 | Estudio de mecanismo | J Cosmet Dermatol | Cambios del TNF-α sérico y tisular como posible mecanismo de los pulsos orales de esteroides |

## Información de Mercado en Colombia

Se listan hasta 5 de al menos 20 registros sanitarios; la lista puede ser parcial.

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19912759 | PRED-F® SUSPENSION OFTALMICA. | SUSPENSION OFTALMICA | PREDNISOLONA | Vigente |
| 19936154 | PREFOX-T® | SUSPENSION OFTALMICA | PREDNISOLONA Y MIDRI TICOS | Vigente |
| 19953438 | PREDNISOLONA 5 MG TABLETAS | TABLETA | PREDNISOLONA | Vigente |
| 19982087 | TQ CORTIOFTAL 1% SUSPENSION OFTALMICA | SUSPENSION OFTALMICA | PREDNISOLONA | Vigente |
| 19984620 | CORTIOFTAL- F SUSPENSIONOFTALMICA ESTERIL | SUSPENSION OFTALMICA | FENILEFRINA COMBINACIONES | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

Como referencia de la literatura compilada, el uso sistémico prolongado de corticosteroides se asocia con aumento de peso, pérdida ósea, alteraciones de glucosa y presión arterial, y supresión del eje hipotálamo-hipófisis-suprarrenal.

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Existe un ensayo aleatorizado controlado con placebo, un metaanálisis en red y varias revisiones sobre corticosteroides en alopecia areata, con un mecanismo inmunológico plausible. Sin embargo, no hay ensayos clínicos registrados, se describen recaídas tras la suspensión y la toxicidad acumulada limita el uso prolongado.

**Para avanzar se necesita:**
- Datos de advertencias y contraindicaciones del prospecto de INVIMA
- Datos detallados del mecanismo de acción (MOA)
- Ensayos clínicos recientes y bien diseñados que comparen la prednisolona con alternativas actuales (por ejemplo, inhibidores de JAK)
- Plan de dosificación y monitoreo de seguridad, con estrategia para limitar la exposición prolongada y manejar las recaídas

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Orapred Odt (prednisolone sodium phosphate) prescribing information, Advanz Pharma (US) Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e379543-c4cf-4e72-953b-db15b7f0c2a1) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Orapred Odt (prednisolone sodium phosphate) prescribing information, Advanz Pharma (US) Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e379543-c4cf-4e72-953b-db15b7f0c2a1) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

