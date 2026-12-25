---
layout: default
title: Finasteride
parent: Solo Predicción del Modelo (L5)
nav_order: 286
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-25
description: "Finasteride: nueva indicación predicha, Hipertricosis universal congénita tipo Ambras (nivel de evidencia L5). Indicación original: Finasteride"
monitor_inn: "FINASTERIDE"
predicted_indications: ["Ambras type hypertrichosis universalis congenita", "hypertrichosis (disease)", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "familial isolated trichomegaly"]
---

# Finasteride
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **6** 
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

## Finasterida: De la indicación registrada (finasterida) a Hipertricosis universal congénita tipo Ambras
{: .text-alpha }

## Resumen en Una Frase

Finasterida es un inhibidor de la 5-alfa-reductasa tipo II, registrado en Colombia en tabletas orales, aunque el texto de indicación de los registros sanitarios solo repite el nombre del fármaco y no detalla la enfermedad aprobada.
El modelo TxGNN predice que podría ser efectivo para **Hipertricosis**, con **0 ensayos clínicos** y **4 publicaciones** de carácter general (revisiones y una herramienta de análisis del cabello) que solo ofrecen apoyo indirecto.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Finasteride (el registro no detalla la enfermedad; el texto solo repite el nombre del fármaco) |
| Nueva Indicación Predicha | Hipertricosis (la predicción de mayor puntaje fue Hipertricosis universal congénita tipo Ambras; se analiza la segunda por contar con literatura) |
| Puntaje de Predicción TxGNN | 0.9999 (Hipertricosis); 0.9999 (Ambras) |
| Nivel de Evidencia | L5 (Hipertricosis); L5 (Ambras) |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 9 de 10) |
| Número de Registros Sanitarios | 10 (vigentes: 9) |
| Decisión Recomendada | Hold |

**Nota sobre la selección:** la primera predicción por puntaje es la hipertricosis universal congénita tipo Ambras (0.9999), sin ningún ensayo ni publicación. Se presenta como foco la hipertricosis general (0.9999) porque es la única con literatura, aunque sea indirecta. Ambas se detallan abajo.

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Finasteride (traducción no oficial): «El desarrollo y el agrandamiento de la glándula prostática dependen del potente andrógeno 5α-dihidrotestosterona (DHT). La 5α-reductasa de tipo II metaboliza la testosterona a DHT en la glándula prostática, el hígado y la piel. […] La finasterida es un inhibidor competitivo y específico de la 5α-reductasa de tipo II, con la que forma lentamente un complejo enzimático estable.» Texto original en inglés: "The development and enlargement of the prostate gland is dependent on the potent androgen, 5α-dihydrotestosterone (DHT). Type II 5α-reductase metabolizes testosterone to DHT in the prostate gland, liver and skin. […] Finasteride is a competitive and specific inhibitor of Type II 5α-reductase with which it slowly forms a stable enzyme complex." ([DailyMed: Proscar (finasteride) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6f988153-fc74-4ca4-b29a-111f750c4a4b), versión del 2026-03-18; consultado el 2026-11-19). Según la información conocida, finasterida es un inhibidor de la 5-alfa-reductasa tipo II que reduce la dihidrotestosterona (DHT), y se usa en patologías dependientes de andrógenos, incluida la pérdida de cabello de patrón masculino.

La conexión con la hipertricosis es débil. La hipertricosis se define como un aumento del crecimiento del vello en zonas **no dependientes de andrógenos**, a diferencia del hirsutismo, que sí es dependiente de andrógenos y puede responder a la inhibición de la 5-alfa-reductasa. Por eso, un mecanismo antiandrogénico no es, en principio, el más adecuado. Las cuatro publicaciones encontradas (1999-2003) tratan de forma conjunta alopecia androgenética, hirsutismo e hipertricosis, y mencionan a finasterida en el contexto de enfermedades del cabello, pero los títulos y resúmenes no demuestran que se haya evaluado específicamente para hipertricosis.

En el caso de la hipertricosis tipo Ambras, se trata de una forma congénita rara asociada a reordenamientos genómicos que afectan la regulación de TRPS1, y su patogenia no es claramente androgeno-dependiente. La predicción es puramente computacional. Se debe revisar la literatura a nivel de resumen completo antes de subir el nivel de evidencia.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [12223963](https://pubmed.ncbi.nlm.nih.gov/12223963/) | 2002 | Revisión | Annales de Dermatologie et de Vénéréologie | Distingue hipertricosis (zonas no androgeno-dependientes; causas iatrogénicas, metabólicas, nutricionales o paraneoplásicas) de hirsutismo (zonas androgeno-dependientes); revisa evaluación y tratamiento |
| [10330884](https://pubmed.ncbi.nlm.nih.gov/10330884/) | 1999 | Revisión | Therapeutische Umschau | Repasa avances terapéuticos en alopecia androgenética e hirsutismo; el tratamiento oral de la alopecia de patrón masculino se discute en este marco |
| [12942187](https://pubmed.ncbi.nlm.nih.gov/12942187/) | 2003 | Revisión | Der Hautarzt | Describe finasterida para la pérdida de cabello de patrón masculino y láser para hipertricosis e hirsutismo; no la propone para hipertricosis |
| [12444520](https://pubmed.ncbi.nlm.nih.gov/12444520/) | 2002 | Metodología/tecnología | Der Hautarzt | Presenta TrichoScan, herramienta digital de análisis del cabello para medir respuesta al tratamiento; no evalúa eficacia de finasterida en hipertricosis |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19940480 | FOLISTER | CAPSULA BLANDA | FINASTERIDE | Vigente |
| 19970940 | FINASTERIDE5MG | TABLETA CUBIERTA CON PELICULA | FINASTERIDA | Vigente |
| 19981163 | FINASTERIDA 1 MG TABLETAS | TABLETA RECUBIERTA | FINASTERIDE | Vigente |
| 20062982 | OPPTEST5 MG TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | FINASTERIDA | Vigente |
| 20135117 | BINFIN® 5.0 MG TABLETA RECUBIERTA | TABLETA RECUBIERTA | FINASTERIDE | Vigente |

Se muestran 5 de 10 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-finasteride-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Finasteride los datos contienen 10 registro(s): 9 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 7 |
| Forma farmacéutica | CAPSULA BLANDA | 1 |
| Forma farmacéutica | TABLETA CUBIERTA CON PELICULA | 1 |
| Titular del registro | HETERO LABS LIMITED | 2 |
| Titular del registro | AUROBINDO PHARMA LIMITED | 2 |
| Titular del registro | PROCAPS S.A. | 1 |
| Titular del registro | TECNOQUIMICAS S.A. | 1 |
| Titular del registro | AMERICAN GENERICS S.A.S. | 1 |
| Titular del registro | HB HUMAN BIOSCIENCE S.A.S. | 1 |
| Titular del registro | otros 1 valor(es) | 1 |
| Descripción ATC | FINASTERIDA | 5 |
| Descripción ATC | FINASTERIDE | 4 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 9 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-finasteride-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (TxGNN/PrimeKG, no texto de prospecto)**: enfermedad hepática y enfermedad de la vesícula biliar.
- **Interacciones farmacológicas**: se identificaron 100 posibles interacciones en la consulta, todas con nivel de gravedad "Desconocido". Entre las primeras figuran calcitriol, doxiciclina, clotrimazol, dolasetrón, diciclomina, clorhexidina, famotidina, ácido acetilsalicílico, amoxicilina, bupropión, pantoprazol, glimepirida, mesalazina, acarbosa, morfina, metformina, omeprazol, sucralfato, palonosetrón y rosiglitazona. Sin clasificación de gravedad, no se puede valorar su relevancia clínica.
- **Desarrollo fetal**: los efectos conocidos de finasterida sobre el desarrollo genital masculino fetal suponen una preocupación de seguridad, en especial para indicaciones en contextos del desarrollo.

Consultar el prospecto para el resto de la información de seguridad.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción tiene un puntaje alto en TxGNN, pero no existen ensayos clínicos y la literatura es indirecta (revisiones generales, sin evaluación específica de finasterida en hipertricosis). Además, la hipertricosis es por definición independiente de andrógenos, lo que debilita la plausibilidad mecanística. Las demás predicciones (Ambras, síndromes malformativos, Dandy-Walker, anomalías del tallo piloso, tricomegalia familiar) son L5, sin evidencia y con base biológica débil o inexistente.

**Para avanzar se necesita:**
- Revisar los resúmenes completos de las publicaciones para confirmar si finasterida fue evaluada realmente en hipertricosis.
- Obtener datos de mecanismo de acción desde DrugBank para cruzar el vínculo mecanístico.
- Descargar y analizar el prospecto de INVIMA (advertencias y contraindicaciones), pendiente y bloqueante para el tamizaje de seguridad.
- Aclarar la indicación aprobada de los registros.
- Clasificar la gravedad de las interacciones farmacológicas con una fuente que no devuelva "Desconocido".
- Evaluar la compatibilidad de vía de administración y la similitud con la indicación original, hoy pendientes.
- Valorar el riesgo en poblaciones pediátricas o en edad fértil antes de considerar cualquier indicación congénita.

<!-- review:begin co-lic-20261105-finasteride-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar la indicación aprobada de los registros, ya que los cuatro están cancelados y no hay producto vigente en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-finasteride-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "ya que los cuatro están cancelados y no hay producto vigente en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Proscar (finasteride) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6f988153-fc74-4ca4-b29a-111f750c4a4b) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 9 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

