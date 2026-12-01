---
layout: default
title: Cholecalciferol
parent: Solo Predicción del Modelo (L5)
nav_order: 155
evidence_level: L5
indication_count: 4
monitor_inn: "Cholecalciferol"
predicted_indications: ["acromesomelic dysplasia, Campailla Martinelli type", "craniofacial conodysplasia", "renal osteodystrophy", "renal tubular acidosis"]
last_modified_at: 2026-12-01
description: "Cholecalciferol: nueva indicación predicha, Displasia acromesomélica, tipo Campailla-Martinelli (nivel de evidencia L5). En Colombia, registros sanitarios del INVIMA: al menos 20"
---

# Cholecalciferol
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **4** 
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

## Colecalciferol: De Multivitaminas y Minerales a Displasia acromesomélica, tipo Campailla-Martinelli
{: .text-alpha }

## Resumen en Una Frase

El colecalciferol (vitamina D3) se comercializa en Colombia en productos clasificados como multivitaminas con minerales y en combinaciones con calcio.
El modelo TxGNN predice que podría ser efectivo para la **displasia acromesomélica tipo Campailla-Martinelli**, una enfermedad esquelética genética rara.
Actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección, por lo que se trata solo de una predicción computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Displasia acromesomélica, tipo Campailla-Martinelli |
| Puntaje de Predicción TxGNN | 0.9978 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 13) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

<!-- review:begin co-lic-20261201y-cholecalciferol-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Indicación Original / Multivitaminas y otros minerales, incluidas combinaciones" El texto anterior era la indicación o el ATC de un producto de varios componentes (SUPRAVITAL), en el que Cholecalciferol es solo uno de los componentes; los datos locales no tienen un producto propio de este fármaco con indicación. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201y-cholecalciferol-1 -->

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Cholecalciferol es (traducción no oficial): «Agonista del receptor de la vitamina D». Texto original en inglés: "Vitamin D receptor agonist" ([ChEMBL CHEMBL1042 (cholecalciferol): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1042), CC BY-SA 3.0; consultado el 2026-11-19). Según la información general conocida, el colecalciferol es un precursor de la vitamina D que el organismo convierte en metabolitos activos. Estos participan en la absorción de calcio y fósforo y en la homeostasis ósea. Su uso en productos con calcio y multivitaminas es coherente con ese papel.

La displasia acromesomélica es un trastorno genético del desarrollo del esqueleto. Suele estar asociada a la vía NPR2/CNP-GMPc, que regula la osificación endocondral. El colecalciferol apoya el metabolismo mineral y óseo, pero los datos disponibles no sustentan un mecanismo directo por el cual pueda corregir el defecto genético de fondo.

Es probable que el puntaje alto (0.9978) refleje la cercanía en la red de conocimiento entre este fármaco y conceptos de hueso y metabolismo mineral. No existe respaldo clínico ni experimental que lo confirme. Debe leerse como una hipótesis computacional, no como una indicación aprobada ni como una relación terapéutica demostrada.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19902785 | CALCIBON D® 315 MG | TABLETA RECUBIERTA | MULTIVITAMINAS Y CALCIO | Vigente |
| 19939451 | MULTI-12/K1 PEDIATRICO | SOLUCION INYECTABLE | COMBINACIONES | Vigente |
| 19940150 | PEDIAVIT ZINC | SOLUCION ORAL | MULTIVITAMINAS Y OTROS MINERALES INCL COMBINACIONES | Vigente |
| 19942963 | ZIVICAL® D TABLETAS | TABLETA CUBIERTA CON PELICULA | CALCIO (DIFERENTES SALES EN COMBINACION) | Vigente |
| 20037895 | CALCIBON D SOYA FORTE TABLETAS | TABLETA | CALCIO (DIFERENTES SALES EN COMBINACION) | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

<!-- review:begin co-lic-20261124b-cholecalciferol-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "La lista puede ser parcial: se muestran los registros incluidos en los datos compilados." Eliminado: advertía que la lista de registros podría ser parcial. La tabla de Información de Mercado en Colombia se genera a partir de los datos del INVIMA (Código Único de Medicamentos, datos al 2026-11-23) e indica cuántos registros muestra y que los datos de este informe solo incluyen parte de los registros. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261124b-cholecalciferol-1 -->

Ningún registro menciona la displasia acromesomélica ni otra enfermedad esquelética genética.

## Consideraciones de Seguridad

- **Contraindicaciones registradas en el grafo de conocimiento** (relaciones del grafo, no texto de prospecto): hipercalcemia, nefrocalcinosis, hiperparatiroidismo, osteítis fibrosa, enfermedad renal, enfermedad hepática, sarcoidosis, trastornos del metabolismo del fósforo, hipertensión, fibrilación auricular, diabetes mellitus, hiperlipidemia, hiperoxaluria primaria, enfermedad de Wilson, hemocromatosis hereditaria y cáncer de próstata y de mama, entre otras. Estas relaciones deben verificarse con el prospecto.
- **Interacciones farmacológicas:** se registró una relación farmacológica con el receptor X farnesoide beta (Nr1h5, especie: ratón), en la que el colecalciferol actúa como metabolito ligando. No corresponde a una interacción medicamentosa clínica con otro fármaco.

Consultar el prospecto para información de seguridad completa.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción tiene un puntaje muy alto, pero no existe ningún ensayo clínico ni publicación que estudie esta enfermedad con colecalciferol, por lo que el nivel de evidencia es L5. Tampoco hay un mecanismo plausible que permita corregir el defecto genético subyacente.

**Para avanzar se necesita:**
- Datos del mecanismo de acción del colecalciferol y una hipótesis biológica que lo conecte con la vía NPR2/CNP-GMPc o con la osificación endocondral.
- Estudios preclínicos o de mecanismo que evalúen el efecto del fármaco en modelos de esta displasia.
- Revisión del prospecto aprobado por INVIMA para advertencias y contraindicaciones.
- Evaluación del riesgo de hipercalcemia y nefrocalcinosis ante cualquier uso en dosis altas.
- Si el interés es la salud ósea, valorar otras indicaciones predichas con más respaldo clínico, como la osteodistrofia renal, que cuenta con ensayos y literatura.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL1042 (cholecalciferol): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1042) |
| 2026-11-24 | Eliminado: "La lista puede ser parcial: se muestran los registros incluidos en los datos compilados." | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | Indicación Original: «Multivitaminas y otros minerales, inclui» → «No consta en los datos locales» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | description: «Multivitaminas y otros minerales, inclui» → «No consta en los datos locales» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

