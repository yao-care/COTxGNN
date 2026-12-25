---
layout: default
title: Azathioprine
parent: Solo Predicción del Modelo (L5)
nav_order: 82
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
monitor_inn: "Azathioprine"
predicted_indications: ["colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome", "WHIM syndrome", "granulomatous disease, chronic, autosomal recessive, 5", "osteoarthritis", "granulomatous disease with defect in neutrophil chemotaxis", "acromesomelic dysplasia, Hunter-Thompson type"]
description: "Azathioprine: nueva indicación predicha, Colobomatous microphthalmia-rhizomelic dysplasia syndrome (nivel de evidencia L5). Indicación original: AZATIOPRINA"
---

# Azathioprine
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **7** 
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

## Azathioprine: Colobomatous microphthalmia-rhizomelic dysplasia syndrome
{: .text-alpha }

> Nota: el modelo TxGNN (aprendizaje profundo) ubica en primer lugar de su lista a "síndrome de microftalmía colobomatosa-displasia rizomélica" (puntaje 1.0000), pero sin evidencia ni plausibilidad biológica. Este puntaje proviene del modelo y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica.

---

## Resumen en Una Frase

La azatioprina es un inmunosupresor análogo de purinas, registrado en Colombia bajo la denominación genérica "AZATIOPRINA" sin una indicación detallada en los registros.
El modelo TxGNN predice que podría ser efectiva para la **enfermedad inflamatoria intestinal**, con **25 ensayos clínicos** y **20 publicaciones** en los datos compilados. Se trata de un uso ya establecido en la práctica clínica, por lo que es más una validación que un reposicionamiento novedoso.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | AZATIOPRINA |
| Nueva Indicación Predicha | Colobomatous microphthalmia-rhizomelic dysplasia syndrome |
| Puntaje de Predicción TxGNN | 1.0000 |
| Nivel de Evidencia | L5 (según la clasificación del análisis; véase la nota en Conclusión) |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 4 de 4) |
| Número de Registros Sanitarios | 4 (vigentes: 4) |
| Decisión Recomendada | Proceed with Guardrails |

---

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Azathioprine es (traducción no oficial): «Inhibidor de la amidofosforribosiltransferasa; inhibidor del ADN». Texto original en inglés: "Amidophosphoribosyltransferase inhibitor; DNA inhibitor" ([ChEMBL CHEMBL1542 (azathioprine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1542), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, la azatioprina se metaboliza a 6-mercaptopurina y luego a nucleótidos de 6-tioguanina, que inhiben la síntesis de purinas e inducen apoptosis de linfocitos T (incluso mediante inhibición de Rac1). Esto reduce la activación inmune de la mucosa intestinal.

La indicación original no está detallada en los registros colombianos, pero la azatioprina es un inmunosupresor de uso clásico. La EII (enfermedad de Crohn y colitis ulcerosa) es un trastorno inflamatorio crónico mediado por el sistema inmune, por lo que la supresión de la proliferación linfocitaria es mecanísticamente coherente. La literatura describe a las tiopurinas como inmunomoduladores de primera línea para mantener la remisión libre de corticoides.

Por ello, la predicción se considera razonable y respaldada por décadas de experiencia clínica. Para la colitis ulcerosa, una revisión Cochrane (con versiones hasta 2025) evalúa su eficacia en el mantenimiento de la remisión; la evidencia es más sólida para el mantenimiento que para la inducción.

---

## Evidencia de Ensayos Clínicos

Se muestran los 10 ensayos más relevantes de EII (de 25 registrados), priorizando los de mayor relevancia directa.

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT07235904](https://clinicaltrials.gov/study/NCT07235904) | Fase 4 | Reclutando | 300 | Mirikizumab "top-down" vs. tratamiento estándar con azatioprina en colitis ulcerosa recién diagnosticada; azatioprina como comparador |
| [NCT02177071](https://clinicaltrials.gov/study/NCT02177071) | Fase 4 | Completado | 211 | Infliximab con antimetabolitos (incluida azatioprina) vs. monoterapia en Crohn en remisión sin esteroides |
| [NCT00537316](https://clinicaltrials.gov/study/NCT00537316) | Fase 3 | Terminado | 242 | Infliximab solo o con azatioprina vs. azatioprina sola en colitis ulcerosa moderada a grave |
| [NCT02247258](https://clinicaltrials.gov/study/NCT02247258) | Fase 2 | Terminado | 63 | Azatioprina sistemática vs. dirigida por endoscopia para prevenir la recurrencia posoperatoria en Crohn ileal |
| [NCT00976690](https://clinicaltrials.gov/study/NCT00976690) | Fase 3 | Completado | 83 | Azatioprina vs. mesalazina para prevenir la recurrencia posoperatoria en Crohn |
| [NCT01564823](https://clinicaltrials.gov/study/NCT01564823) | Fase 3 | Completado | 86 | Adalimumab vs. azatioprina para prevenir la recurrencia endoscópica posoperatoria en Crohn |
| [NCT01235689](https://clinicaltrials.gov/study/NCT01235689) | Fase 3 | Completado | 252 | Dos algoritmos de tratamiento en Crohn moderado a grave; participación de azatioprina no confirmada |
| [NCT02425852](https://clinicaltrials.gov/study/NCT02425852) | Fase 4 | Completado | 65 | Infliximab + azatioprina vs. corticoides + azatioprina en colitis aguda grave |
| [NCT00521950](https://clinicaltrials.gov/study/NCT00521950) | N/A | Completado | 853 | Genotipificación de TPMT antes de tiopurinas en EII; relevante para dosificación y seguridad |
| [NCT03101800](https://clinicaltrials.gov/study/NCT03101800) | Fase 3 | Desconocido | 84 | Azatioprina en dosis baja + alopurinol vs. azatioprina sola en colitis ulcerosa |

Varios ensayos de Fase 3 fueron terminados antes de tiempo o tienen inscripción pequeña, lo que limita su peso.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [40013523](https://pubmed.ncbi.nlm.nih.gov/40013523/) | 2025 | Revisión sistemática (Cochrane) | Cochrane Database Syst Rev | Actualización sobre azatioprina y 6-mercaptopurina para mantener la remisión en colitis ulcerosa |
| [27192092](https://pubmed.ncbi.nlm.nih.gov/27192092/) | 2016 | Revisión sistemática (Cochrane) | Cochrane Database Syst Rev | Eficacia de tiopurinas en el mantenimiento de la remisión en colitis ulcerosa |
| [39586616](https://pubmed.ncbi.nlm.nih.gov/39586616/) | 2025 | Ensayo clínico (ECA) | Gut | Infliximab "top-down" + azatioprina vs. azatioprina sola en colitis aguda grave respondedora a esteroides (ensayo ACTIVE) |
| [29293971](https://pubmed.ncbi.nlm.nih.gov/29293971/) | 2018 | Revisión | J Crohns Colitis | Panorama del tratamiento con tiopurinas en EII |
| [19072367](https://pubmed.ncbi.nlm.nih.gov/19072367/) | 2008 | Revisión | Expert Rev Gastroenterol Hepatol | Mecanismo molecular y datos clínicos que documentan la eficacia de tiopurinas |
| [16048561](https://pubmed.ncbi.nlm.nih.gov/16048561/) | 2005 | Revisión | J Gastroenterol Hepatol | Farmacogenética y monitoreo de metabolitos; toxicidad grave en 9-25 % de los pacientes |
| [15177535](https://pubmed.ncbi.nlm.nih.gov/15177535/) | 2004 | Revisión | Gastroenterol Clin North Am | Eficacia y toxicidad de azatioprina y 6-mercaptopurina en EII |
| [37586320](https://pubmed.ncbi.nlm.nih.gov/37586320/) | 2023 | Preclínico/mecanístico | Cell Rep Med | Bacterias comensales (Blautia wexlerae) favorecen el fracaso terapéutico al reducir la biodisponibilidad de 6-MP |
| [30889246](https://pubmed.ncbi.nlm.nih.gov/30889246/) | 2019 | Preclínico/mecanístico | Inflamm Bowel Dis | La azatioprina induce autofagia vía mTORC1 y PERK |
| [32799195](https://pubmed.ncbi.nlm.nih.gov/32799195/) | 2020 | Revisión | Digestion | Asociación entre EII y neoplasias malignas |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20023909 | AZATIOPRINA50 MG | TABLETA | AZATIOPRINA | Vigente |
| 20137850 | AZAKEM® 50 MG TABLETAS | TABLETA | AZATIOPRINA | Vigente |
| 20141515 | AZATIOPRINA 50 MG TABLETA RECUBIERTA | TABLETA RECUBIERTA | AZATIOPRINA | Vigente |
| 46266 | IMURAN® 50 MG | TABLETA RECUBIERTA | AZATIOPRINA | Vigente |

Se muestran los 4 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

## Citotoxicidad

Aunque no es un antineoplásico clásico, la azatioprina es un antimetabolito de purinas con efecto citotóxico sobre células en proliferación; la información se resume por esta razón.

<!-- review:begin co-lic-20261105-azathioprine-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Los cuatro registros sanitarios están cancelados; no hay productos vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-azathioprine-1 -->

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Inmunosupresor antimetabolito (análogo de purinas, clase tiopurina) |
| Riesgo de Mielosupresión | Alto en personas con deficiencia de TPMT/NUDT15 (leucopenia, trombocitopenia, anemia) |
| Clasificación de Emetogenicidad | Baja a moderada |
| Items de Monitoreo | Hemograma con diferencial, función hepática y renal, genotipo TPMT/NUDT15 antes de iniciar |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto y las normas institucionales de manejo de fármacos citotóxicos |

---

<!-- review:begin co-lf-20261225-azathioprine-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Azathioprine los datos contienen 4 registro(s): 4 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA | 2 |
| Forma farmacéutica | TABLETA RECUBIERTA | 2 |
| Titular del registro | RPG LIFE SCIENCES LIMITED | 1 |
| Titular del registro | ALKEM LABORATORIES LIMITED | 1 |
| Titular del registro | CLINICOS Y HOSPITALARIOS DE COLOMBIA S.A.S. | 1 |
| Titular del registro | ASPEN LABS S.A. DEC.V.. MEXICO | 1 |
| Descripción ATC | AZATIOPRINA | 4 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 4 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-azathioprine-1 -->

## Consideraciones de Seguridad

- **Condiciones asociadas a contraindicación o riesgo (grafo de conocimiento, no texto del prospecto):** pancreatitis, trombocitopenia, anemia (incluida la macrocítica), insuficiencia renal, enfermedades infecciosas (fúngicas y dermatofitosis), linfoma (incluido linfoma primario del sistema nervioso central, linfosarcoma y linfoma hepatoesplénico de células T), trombosis de la vena hepática y síndrome de Budd-Chiari.
- **Interacciones farmacológicas (100 registradas; se muestran las principales):**
  - Moderadas: mesalazina, balsalazida, olsalazina y sulfasalazina (aminosalicilatos, de uso frecuente en EII).
  - Leves: acetato, gluconato y sulfato de zinc.
  - Nivel no clasificado: epinefrina, anfotericina B, ácido acetilsalicílico, calcitriol, pantoprazol, glimepirida, doxiciclina, clotrimazol, morfina, metformina, omeprazol, sucralfato y rosiglitazona.
- **Guardarraíles clínicos identificados:** genotipificación de TPMT/NUDT15, monitoreo de mielosupresión y hepatotoxicidad, y vigilancia del riesgo de linfoma y neoplasias (especialmente en combinación con anti-TNF).

Para advertencias y contraindicaciones del prospecto, consultar el prospecto del producto.

---

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Existe una base amplia de ensayos clínicos (Fase 2 a 4), revisiones Cochrane y un ensayo reciente (ACTIVE, 2025) que respaldan el uso de azatioprina en EII y colitis ulcerosa, con mecanismo bien establecido. Sin embargo, es un uso ya consolidado más que un reposicionamiento nuevo, varios ensayos de Fase 3 fueron terminados prematuramente y el medicamento figura en los datos del INVIMA en Colombia (estado actual en el Resumen rápido y en la tabla de Información de Mercado en Colombia).

<!-- review:begin co-lic-20261201s-azathioprine-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Sin embargo, es un uso ya consolidado más que un reposicionamiento nuevo, varios ensayos de Fase 3 fueron terminados prematuramente y el medicamento está comercializado en Colombia, con 4 registros sanitarios vigentes de 4." Se eliminaron cifras o estados fijos de los registros sanitarios (revisión 2026-12-01), porque cambian con los datos semanales del INVIMA; las cifras y el estado actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201s-azathioprine-1 -->

**Para avanzar se necesita:**
- Verificar la disponibilidad real del producto en Colombia.
- Obtener las advertencias y contraindicaciones del prospecto desde INVIMA, lo cual es un vacío bloqueante para el tamizaje de seguridad.
- Completar los datos del mecanismo de acción desde DrugBank.
- Implementar un plan de seguridad: genotipificación TPMT/NUDT15, hemograma y pruebas hepáticas periódicas, y vigilancia de infecciones y neoplasias.
- Nota sobre el nivel de evidencia: el L1 asignado se apoya en ensayos de Fase 3 con varios terminados antes de tiempo y en revisiones Cochrane; conviene confirmar que se cumpla el criterio de al menos 2 ECA de Fase 3 completados (los Fase 3 completados en los datos son NCT01235689, NCT01564823 y NCT00976690, de los cuales solo los dos últimos comparan directamente con azatioprina).
- Descartar las demás predicciones de alto puntaje sin evidencia (por ejemplo, síndromes malformativos, displasias esqueléticas, síndrome WHIM y enfermedades granulomatosas crónicas), que carecen de plausibilidad biológica y, en algunos casos, podrían ser perjudiciales por el riesgo de inmunosupresión adicional.

<!-- review:begin co-lic-20261105-azathioprine-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Verificar la disponibilidad real del producto en Colombia, dado que no hay registros vigentes (renovar o tramitar un nuevo registro)." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-azathioprine-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Los cuatro registros sanitarios están cancelados; no hay productos vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que no hay registros vigentes (renovar o tramitar un nuevo registro)" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL1542 (azathioprine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1542) |
| 2026-12-01 | „comercializado, 4 registros vigentes de 4“ → figura en los datos del INVIMA (ver Resumen rápido y tabla) | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 4 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

