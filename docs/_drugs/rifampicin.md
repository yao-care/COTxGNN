---
layout: default
title: Rifampicin
parent: Evidencia Moderada (L3-L4)
nav_order: 558
evidence_level: L4
indication_count: 10
last_modified_at: 2026-11-25
description: "Rifampicin: nueva indicación predicha, Conjuntivitis (nivel de evidencia L4). Indicación original: No especificada en los registros (el texto de indicación solo indica…"
monitor_inn: "rifampicin"
predicted_indications: ["conjunctivitis", "multiple endocrine neoplasia", "acne (disease)", "conjunctivitis (disease)", "HIV infectious disease", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "rheumatoid arthritis", "acute contagious conjunctivitis", "simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome"]
---

# Rifampicin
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

## Rifampicina: De Indicación No Especificada a Conjuntivitis
{: .text-alpha }

## Resumen en Una Frase

Rifampicina es un antibiótico de amplio espectro (inhibidor de la ARN polimerasa bacteriana), cuyos registros sanitarios colombianos no detallan la indicación aprobada (solo figura el nombre del principio activo).
El modelo TxGNN predice que podría ser efectivo para **conjuntivitis**, pero **no hay ensayos clínicos registrados** y la evidencia se limita a **20 publicaciones**, en su mayoría antiguas o indirectas (estudios de susceptibilidad microbiológica, reportes de caso y un ensayo de tracoma de 1975).

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No especificada en los registros (el texto de indicación solo indica "Rifampicina") |
| Nueva Indicación Predicha | Conjuntivitis |
| Puntaje de Predicción TxGNN | 0.9995 |
| Nivel de Evidencia | L4 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 5) |
| Número de Registros Sanitarios | 5 (vigentes: 2) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Rifampicin (traducción no oficial): «La rifampicina inhibe la actividad de la ARN polimerasa dependiente de ADN en los microorganismos sensibles de Mycobacterium tuberculosis. En concreto, interactúa con la ARN polimerasa bacteriana, pero no inhibe la enzima de los mamíferos.» Texto original en inglés: "Rifampin inhibits DNA-dependent RNA polymerase activity in susceptible Mycobacterium tuberculosis organisms. Specifically, it interacts with bacterial RNA polymerase but does not inhibit the mammalian enzyme." ([DailyMed: rifampin prescribing information, Mylan Institutional LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8be91604-d7cd-4f2b-997d-e3364e4092e5), versión del 2026-05-05; consultado el 2026-11-19). Según la información conocida, la rifampicina es un inhibidor de la ARN polimerasa dependiente de ADN bacteriana, con actividad contra bacterias Gram positivas, micobacterias, *Chlamydia* y otros patógenos oculares. Su eficacia como antibiótico está bien establecida en otras indicaciones infecciosas.

Mecanísticamente, un antibacteriano con actividad contra *Staphylococcus aureus* y *Chlamydia trachomatis* podría ser aplicable a conjuntivitis infecciosa, ya que estos microorganismos están entre sus causas. La literatura incluye un ensayo controlado de 1975 en tracoma (pomada de rifampicina al 1% frente a tetraciclina y ácido bórico) y un ensayo abierto de 1977 con 63 pacientes con infección ocular por clamidia, donde un curso de 6-7 semanas de pomada de rifampicina logró cerca de un 90% de curación clínica y microbiológica.

Sin embargo, la evidencia es antigua e indirecta y existen alternativas tópicas bien establecidas. Además, las entradas "conjunctivitis" y "conjunctivitis (disease)" del modelo son prácticamente duplicadas y deberían evaluarse en conjunto.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para conjuntivitis.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [1096630](https://pubmed.ncbi.nlm.nih.gov/1096630/) | 1975 | Estudio clínico controlado (tracoma) | Am J Ophthalmol | Pomada de rifampicina al 1% o tetraciclina al 1% frente a ácido bórico al 5% en escolares tunecinos con tracoma activo, dos veces al día durante 10 semanas |
| [322700](https://pubmed.ncbi.nlm.nih.gov/322700/) | 1977 | Ensayo abierto | Br J Ophthalmol | En 63 pacientes con infección ocular por clamidia, 3 semanas de pomada de rifampicina fueron insuficientes; 6-7 semanas lograron cerca de 90% de curación |
| [33457332](https://pubmed.ncbi.nlm.nih.gov/33457332/) | 2020 | Encuesta microbiológica | Adv Biomed Res | Etiología bacteriana y susceptibilidad antibiótica en aislados de conjuntivitis en Kashan, Irán |
| [8363150](https://pubmed.ncbi.nlm.nih.gov/8363150/) | 1993 | Estudio microbiológico | An Esp Pediatr | Conjuntivitis neonatal: cultivo positivo en 84% de 50 muestras, con alta sensibilidad a la mayoría de antibióticos probados |
| [30347565](https://pubmed.ncbi.nlm.nih.gov/30347565/) | 2018 | Estudio de susceptibilidad | Zhonghua Yan Ke Za Zhi | Tipificación genética y susceptibilidad de *S. aureus* aislado de queratitis o conjuntivitis |
| [21191558](https://pubmed.ncbi.nlm.nih.gov/21191558/) | 2010 | Estudio de susceptibilidad | Rev Esp Quimioter | Susceptibilidad antibiótica de *Corynebacterium macginleyi* causante de conjuntivitis |
| [6723550](https://pubmed.ncbi.nlm.nih.gov/6723550/) | 1984 | Revisión | Drugs | Epidemiología y terapia de infecciones por *Chlamydia trachomatis*, incluida la ocular |
| [5005929](https://pubmed.ncbi.nlm.nih.gov/5005929/) | 1971 | Revisión | Ann Ophthalmol | Revisión general sobre rifampicina |
| [39336466](https://pubmed.ncbi.nlm.nih.gov/39336466/) | 2024 | Reporte de caso | Medicina (Kaunas) | Síndrome oculoglandular de Parinaud con ADN de *Bartonella* detectado en córnea y conjuntiva |
| [1247775](https://pubmed.ncbi.nlm.nih.gov/1247775/) | 1976 | Carta/reporte | Br Med J | Toxicidad ocular por rifampicina (relevante para la seguridad) |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20677 | RIFAMPICINA 300MG CAPSULAS | CAPSULA DURA | RIFAMPICINA | Vigente |
| 30168 | RIFAMPICINA 300 MG | CAPSULA DURA | RIFAMPICINA | Vigente |
| 20003165 | FORECOX-TRAC TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | RIFAMPICINA PIRAZINAMIDA ETAMBUTOL ISONIAZIDA | Temp. no comerc - Vigente |
| 20050866 | RIFAMPICINA 300 MG + ISONIAZIDA 150 MG | TABLETA RECUBIERTA | RIFAMPICINA ISONIAZIDA | Temp. no comerc - Vigente |
| 20088216 | IRUDERM CREMA | CREMA TOPICA | ANTIBIÓTICOS Y ANTIPARASITARIOS COMBINACIONES | Temp. no comercializado - En Trámite Renov |

Se muestran los 5 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-rifampicin-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Rifampicin los datos contienen 5 registro(s): 2 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | CAPSULA DURA | 2 |
| Titular del registro | TECNOQUIMICAS S.A. | 1 |
| Titular del registro | COLMED LTDA | 1 |
| Descripción ATC | RIFAMPICINA | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 2 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-rifampicin-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones y condiciones de riesgo (según el grafo de conocimiento del modelo, no texto de prospecto):** insuficiencia hepática (incluida la aguda), hepatitis y enfermedad hepática, porfiria (hereditaria y otros trastornos del metabolismo de porfirinas), enfermedad de la vesícula biliar, trombocitopenia, neutropenia, agranulocitosis, pancitopenia, anemia (incluida macrocítica y aplásica), diabetes mellitus y cetoacidosis diabética, gota, neuropatía periférica y enfermedades del sistema nervioso periférico, abuso o dependencia de sustancias, acetilación lenta, meningitis no infecciosa, y trastornos de ansiedad, neuróticos y distímicos.
- **Interacciones farmacológicas:** se identificaron 256 interacciones; las 20 mostradas son de nivel moderado, entre ellas rabeprazol, omeprazol, doxiciclina, claritromicina, metronidazol, metformina, pioglitazona, canagliflozina, clorpropamida, bupropión, aprepitant, morfina, corticoides (hidrocortisona, dexametasona, betametasona, triamcinolona) y derivados de vitamina D (colecalciferol, calcifediol, calcitriol). La rifampicina es un potente inductor enzimático, lo que explica la amplitud de estas interacciones.
- **Toxicidad ocular:** la literatura incluida reporta toxicidad ocular asociada a rifampicina (1976).
- No se dispone de advertencias del prospecto de INVIMA; se recomienda consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción tiene un puntaje alto (0.9995), pero no hay ensayos clínicos registrados y la evidencia proviene de estudios antiguos, indirectos (tracoma, infección por clamidia) y de susceptibilidad microbiológica. Además, existen alternativas tópicas bien establecidas.

<!-- review:begin co-lic-20261105-rifampicin-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, existen alternativas tópicas bien establecidas, y no hay registros sanitarios vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-rifampicin-1 -->

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de INVIMA (advertencias y contraindicaciones), que constituye un vacío bloqueante para el cribado de seguridad.
- Obtener datos del mecanismo de acción desde DrugBank.
- Confirmar la indicación original aprobada, ya que los registros solo citan el nombre del principio activo.
- Evaluar la rifampicina frente a las terapias tópicas actuales mediante revisión sistemática o estudio clínico moderno.
- Considerar que otras indicaciones predichas con más evidencia (artritis reumatoide, nivel L3, o hidradenitis supurativa dentro de acné, nivel L4) también requieren estudios modernos antes de cualquier avance.

<!-- review:begin co-lic-20261105-rifampicin-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Fusionar las entradas duplicadas de conjuntivitis y evaluar la compatibilidad de vía de administración (una formulación oftálmica tópica no existe actualmente en Colombia; solo hay cápsulas orales, ambas canceladas). / Evaluar la rifampicina frente a las terapias tópicas actuales mediante revisión sistemática o estudio clínico moderno." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-rifampicin-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "y no hay registros sanitarios vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Fusionar las entradas duplicadas de conjuntivitis y evaluar la compatibilidad de vía de administración (una formulación oftálmica tópica no " | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: rifampin prescribing information, Mylan Institutional LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8be91604-d7cd-4f2b-997d-e3364e4092e5) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 2 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

