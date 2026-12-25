---
layout: default
title: Bacitracin
parent: Solo Predicción del Modelo (L5)
nav_order: 88
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Bacitracin: nueva indicación predicha, Queratoconjuntivitis epitelial punteada (nivel de evidencia L5). Indicación original: Dexametasona y antiinfecciosos"
monitor_inn: "bacitracin"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "exposure keratitis", "non-human animal disease", "otitis externa", "postinfectious vasculitis", "post-bacterial disorder", "infective urethral stricture", "post-infectious syndrome", "infection-related hemolytic uremic syndrome", "Chagas cardiomyopathy"]
---

# Bacitracin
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

## Bacitracina: De Dexametasona y Antiinfecciosos a Queratoconjuntivitis Epitelial Punteada
{: .text-alpha }

## Resumen en Una Frase

La bacitracina es un antibiótico polipeptídico de uso tópico, registrado en Colombia en una pomada oftálmica combinada con dexametasona y antiinfecciosos.
El modelo TxGNN predice que podría ser efectiva para **queratoconjuntivitis epitelial punteada**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta predicción específica; se trata únicamente de una predicción computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Dexametasona y antiinfecciosos |
| Nueva Indicación Predicha | Queratoconjuntivitis epitelial punteada |
| Puntaje de Predicción TxGNN | 1.0000 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Bacitracin es (traducción no oficial): «Inhibidor del pirofosfato de C55-isoprenilo». Texto original en inglés: "C55-isoprenyl pyrophosphate inhibitor" ([ChEMBL CHEMBL1200558 (bacitracin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200558), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, la bacitracina es un antibiótico polipeptídico tópico con actividad contra bacterias Gram-positivas y se utiliza en formulaciones oftálmicas.

La queratoconjuntivitis epitelial punteada suele tener origen viral o tóxico, por lo que un mecanismo antibacteriano tiene una relevancia mecanística débil. La relación con la indicación original (una pomada oftálmica con corticoide y antiinfecciosos) es únicamente la localización ocular, y no existe un vínculo mecanístico sólido.

El puntaje elevado de TxGNN es una predicción computacional sin respaldo de estudios reales. Por ello, la plausibilidad de esta predicción es baja y debe interpretarse con cautela.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19987850 | ALTRACINE - A UNGÜENTO | UNGUENTO OFTALMICO | DEXAMETASONA Y ANTIINFECCIOSOS | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-bacitracin-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Bacitracin los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | UNGUENTO OFTALMICO | 1 |
| Titular del registro | OFTALMOQUIMICA S.A. | 1 |
| Descripción ATC | DEXAMETASONA Y ANTIINFECCIOSOS | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-bacitracin-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones señaladas en el grafo de conocimiento (no provienen del prospecto):** epilepsia, enfermedad renal, enfermedad hepática, enfermedad de la vesícula biliar, queratitis por herpes simple, insuficiencia suprarrenal/enfermedad de Addison, glaucoma de ángulo abierto, hipertensión ocular, diabetes mellitus y cetoacidosis diabética, insuficiencia respiratoria, miastenia gravis y enfermedades de la unión neuromuscular, atrofia cutánea, telangiectasia, enfermedad vascular periférica, bloqueo auriculoventricular, e infecciones oculares (conjuntivitis, infecciones fúngicas o virales del ojo). Varias de estas probablemente reflejan el componente corticoide de la combinación original y no la bacitracina sola.
- **Interacciones farmacológicas:** se identificaron 84 interacciones. Las de nivel **mayor** incluyen kanamicina, neomicina, estreptomicina (riesgo aditivo de nefrotoxicidad/ototoxicidad con aminoglucósidos), deferasirox y medios de contraste yodados (diatrizoato, iodipamida, iodixanol, iohexol). Las de nivel **moderado** incluyen mesalazina, balsalazida, olsalazina, sulfasalazina, exenatida, vancomicina y ácido picosulfúrico.
- **Nefrotoxicidad:** la bacitracina de uso parenteral tiene nefrotoxicidad conocida, lo que genera preocupación si se considerara cualquier uso con exposición sistémica.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo (L5), sin ensayos ni literatura, y el mecanismo antibacteriano tiene poca relación con una queratoconjuntivitis de origen mayormente viral o tóxico.

<!-- review:begin co-lic-20261105-bacitracin-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción se basa solo en el modelo (L5), sin ensayos ni literatura, y el mecanismo antibacteriano tiene poca relación con una queratoconjuntivitis de origen mayormente viral o tóxico. Además, el único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-bacitracin-1 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción y del prospecto (advertencias y contraindicaciones) del producto.
- Evidencia clínica o preclínica que vincule la bacitracina con esta enfermedad.
- Confirmar la situación regulatoria.
- Como alternativa, priorizar la indicación de **otitis externa** (nivel L4), que cuenta con un estudio clínico de una pomada con polimixina B y bacitracina, aunque con evidencia indirecta y basada en combinaciones.

<!-- review:begin co-lic-20261105-bacitracin-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Confirmar la situación regulatoria, dado que no hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-bacitracin-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Además, el único registro sanitario en Colombia está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que no hay registros vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL1200558 (bacitracin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200558) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

