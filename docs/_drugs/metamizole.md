---
layout: default
title: Metamizole
parent: Evidencia Moderada (L3-L4)
nav_order: 433
evidence_level: L4
indication_count: 9
last_modified_at: 2026-11-24
description: "Metamizole: nueva indicación predicha, Artritis reumatoide (nivel de evidencia L4). Indicación original: Butilescopolamina y analgésicos"
monitor_inn: "metamizole"
drugbank_id: DB04817
predicted_indications: ["rheumatoid arthritis", "migraine disorder", "exostosis", "migraine with brainstem aura", "gout", "antithrombin deficiency type 2", "brachydactyly-syndactyly syndrome", "tendinitis", "factor 5 excess with spontaneous thrombosis"]
---

# Metamizole
{: .fs-9 }

Nivel de evidencia: **L4** | Indicaciones predichas: **9** 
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

## Metamizol: De Analgésico/Antiespasmódico a Artritis Reumatoide
{: .text-alpha }

## Resumen en Una Frase

Metamizol (dipirona) se comercializó en Colombia en una solución inyectable combinada con hioscina (butilescopolamina), indicada como analgésico y antiespasmódico.
El modelo TxGNN predice que podría ser efectivo para **artritis reumatoide**, pero no existen ensayos clínicos y la literatura recuperada trata sobre seguridad e interacciones, no sobre eficacia, por lo que la evidencia que lo respalda es mínima.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Butilescopolamina y analgésicos |
| Nueva Indicación Predicha | Artritis reumatoide |
| Puntaje de Predicción TxGNN | 0.9978 |
| Nivel de Evidencia | L4 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 3 de 3) |
| Número de Registros Sanitarios | 3 (vigentes: 3) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Metamizole es (traducción no oficial): «Inhibidor de la ciclooxigenasa». Texto original en inglés: "Cyclooxygenase inhibitor" ([ChEMBL CHEMBL3989803 (dipyrone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3989803), CC BY-SA 3.0; consultado el 2026-12-01). Según la información conocida, metamizol es un analgésico y antipirético no opioide con actividad antiinflamatoria débil, atribuida a inhibición de la ciclooxigenasa (COX) y a mecanismos centrales. Su utilidad en dolor y fiebre está ampliamente documentada.

Mecanísticamente, el alivio sintomático del dolor en enfermedades reumáticas es plausible. Sin embargo, esto es distinto de modificar la enfermedad: metamizol no ha demostrado efecto sobre la progresión de la artritis reumatoide. La indicación original (analgesia y espasmo) comparte con la nueva únicamente el componente del dolor.

La literatura recuperada se refiere a la seguridad (agranulocitosis cuando se usa junto con metotrexato), interacciones y patrones de prescripción. El puntaje tan alto del modelo no está respaldado por evidencia clínica, y el riesgo de mielotoxicidad aditiva con metotrexato es una preocupación importante.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [42604876](https://pubmed.ncbi.nlm.nih.gov/42604876/) | 2026 | Farmacovigilancia | Naunyn-Schmiedeberg's Arch Pharmacol | Análisis de EudraVigilance sobre agranulocitosis en reportes de metotrexato para AR con uso concomitante de metamizol |
| [40188149](https://pubmed.ncbi.nlm.nih.gov/40188149/) | 2025 | Farmacovigilancia | Arthritis Res Ther | Reacciones renales y hepáticas por metotrexato en AR y posible influencia de analgésicos concomitantes |
| [33825975](https://pubmed.ncbi.nlm.nih.gov/33825975/) | 2021 | Análisis de reclamaciones | Z Rheumatol | Frecuencia de prescripción de analgésicos en pacientes con enfermedades reumáticas en Alemania |
| [21412604](https://pubmed.ncbi.nlm.nih.gov/21412604/) | 2011 | Transversal | Rev Bras Reumatol | Posibles interacciones farmacológicas en pacientes con AR |
| [23238666](https://pubmed.ncbi.nlm.nih.gov/23238666/) | 2013 | Revisión farmacodinámica | Thromb Haemost | Interacción de AINE con el efecto antiplaquetario de la aspirina |
| [18679134](https://pubmed.ncbi.nlm.nih.gov/18679134/) | 2008 | Transversal | J Clin Rheumatol | Alergias a fármacos más frecuentes en lupus que en AR |
| [2041854](https://pubmed.ncbi.nlm.nih.gov/2041854/) | 1991 | Reporte de caso | Postgrad Med J | Insuficiencia exocrina tipo Sjögren tras necrólisis epidérmica tóxica inducida por metamizol |

Ninguna de estas publicaciones evalúa la eficacia de metamizol en artritis reumatoide.

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19959402 | DIPIRONA 2.5 G + HIOSCINA 20 MG/5 ML SOLUCION INYECTABLE | SOLUCION INYECTABLE | BUTILESCOPOLAMINA Y ANALGESICOS | Vigente |
| 20017069 | DOSALDIN® GOTAS | SOLUCION ORAL | METAMIZOL SODIO COMBINACIONES EXCLUYENDO SICOLEPTICOS | Vigente |
| 39815 | NEOSALDINA® GOTAS | SOLUCION ORAL | METAMIZOL SODIO COMBINACIONES EXCLUYENDO SICOLEPTICOS | Vigente |

Se muestran los 3 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-metamizole-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Metamizole los datos contienen 3 registro(s): 3 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION ORAL | 2 |
| Forma farmacéutica | SOLUCION INYECTABLE | 1 |
| Titular del registro | LABORATORIO BIOSANO S.A. | 1 |
| Titular del registro | LABQUIFAR LTDA. | 1 |
| Titular del registro | DAMUZI COMPANY S.A. | 1 |
| Descripción ATC | METAMIZOL SODIO COMBINACIONES EXCLUYENDO SICOLEPTICOS | 2 |
| Descripción ATC | BUTILESCOPOLAMINA Y ANALGESICOS | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 3 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-metamizole-1 -->

## Consideraciones de Seguridad

- **Agranulocitosis:** la literatura recuperada asocia metamizol con agranulocitosis, y el uso junto con metotrexato (tratamiento estándar de la AR) plantea un riesgo aditivo de toxicidad hematológica.
- **Interacciones farmacológicas:** no se encontraron interacciones registradas en la base consultada, lo que no equivale a ausencia de interacciones; la literatura señala la relevancia de la combinación con metotrexato.

Para advertencias y contraindicaciones detalladas, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No hay ensayos clínicos ni estudios de eficacia en artritis reumatoide; la literatura se limita a seguridad y patrones de uso. Además, el riesgo de agranulocitosis con metotrexato es relevante.

<!-- review:begin co-lic-20261105-metamizole-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el único registro sanitario en Colombia está cancelado y el riesgo de agranulocitosis con metotrexato es relevante." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-metamizole-1 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción y evidencia de un efecto más allá del alivio sintomático
- Estudios clínicos específicos en artritis reumatoide (por ejemplo, como analgésico adyuvante)
- Revisión de las advertencias y contraindicaciones del prospecto
- Evaluación del perfil de seguridad hematológica en pacientes tratados con metotrexato
- Aclarar la situación regulatoria

<!-- review:begin co-lic-20261105-metamizole-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar la situación regulatoria, dado que el registro está cancelado" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-metamizole-2 -->

**Nota:** Entre las demás predicciones, la migraña (L3, estudio comparativo con clonixinato de lisina y revisiones) tiene mayor respaldo clínico que la artritis reumatoide y podría ser una línea de investigación más prometedora.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "el único registro sanitario en Colombia está cancelado y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que el registro está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL3989803 (dipyrone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3989803) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 3 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

