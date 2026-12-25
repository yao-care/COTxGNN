---
layout: default
title: Mupirocin
parent: Solo Predicción del Modelo (L5)
nav_order: 458
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-25
description: "Mupirocin: nueva indicación predicha, Empiema pleural (nivel de evidencia L5). Indicación original: Mupirocina"
monitor_inn: "mupirocin"
predicted_indications: ["pleural empyema (disease)", "punctate epithelial keratoconjunctivitis"]
---

# Mupirocin
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **2** 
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

## Mupirocina: De Indicación Registrada (Mupirocina tópica) a Empiema Pleural
{: .text-alpha }

## Resumen en Una Frase

Mupirocina es un antibiótico de uso tópico, registrado en Colombia bajo el producto PRESIDERM® (ungüento tópico), cuya indicación aprobada figura únicamente como "mupirocina".
El modelo TxGNN predice que podría ser efectivo para **empiema pleural**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: se trata solo de una predicción computacional.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Mupirocina (el registro sanitario no detalla la indicación clínica) |
| Nueva Indicación Predicha | Empiema pleural |
| Puntaje de Predicción TxGNN | 0.9949 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 5 de 5) |
| Número de Registros Sanitarios | 5 (vigentes: 5) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Mupirocin (traducción no oficial): «La mupirocina es un antibacteriano inhibidor de la ARN sintetasa. […] La mupirocina inhibe la síntesis de proteínas bacterianas mediante la unión reversible y específica a la isoleucil-ARN de transferencia (ARNt) sintetasa bacteriana. La mupirocina es bactericida a las concentraciones alcanzadas mediante la administración tópica.» Texto original en inglés: "Mupirocin is an RNA synthetase inhibitor antibacterial. […] Mupirocin inhibits bacterial protein synthesis by reversibly and specifically binding to bacterial isoleucyl-transfer RNA (tRNA) synthetase. Mupirocin is bactericidal at concentrations achieved by topical administration." ([DailyMed: Pirnuo (mupirocin) prescribing information, Glenmark Pharmaceuticals Inc., USA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=89c43f7b-1a88-45bf-a356-07518d4e7870), versión del 2020-03-20; consultado el 2026-11-19). Según la información conocida, la mupirocina es un antibacteriano tópico que inhibe la isoleucil-tRNA sintetasa bacteriana y es activo sobre todo contra cocos grampositivos, como *Staphylococcus aureus* (incluido el SARM) y estreptococos.

Estos microorganismos pueden causar empiema pleural, por lo que existe un vínculo antibacteriano teórico entre la indicación original y la nueva.

Sin embargo, el vínculo no es clínicamente aplicable. La mupirocina se formula para uso tópico, tiene exposición sistémica insignificante y se metaboliza rápidamente a ácido mónico inactivo, por lo que no alcanzaría concentraciones terapéuticas en el espacio pleural. El empiema pleural se maneja con drenaje y antibióticos sistémicos. El puntaje de TxGNN (0.9949) es solo una predicción computacional.

**Segunda predicción (referencia):** queratoconjuntivitis epitelial punteada (puntaje 0.9910, nivel L5, Hold). Su vínculo con la actividad antiestafilocócica es indirecto y solo aplicaría al subgrupo de origen bacteriano. El ungüento no está formulado ni aprobado para uso oftálmico, y sus excipientes (polietilenglicol) generan dudas de tolerabilidad ocular. Existen alternativas oftálmicas establecidas.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19952603 | PRESIDERM® | UNGUENTO TOPICO | MUPIROCINA | Vigente |
| 19964644 | MUPICARE®UNGUENTO 2 % | UNGUENTO TOPICO | MUPIROCINA | Vigente |
| 20018316 | DERMA Q CREMA TOPICA | CREMA TOPICA | MOMETASONE | Vigente |
| 20164323 | MUPIRAL ® UNGUENTO | UNGUENTO TOPICO | MUPIROCINA | Vigente |
| 20283806 | OCHNEXIN®UNGÜENTO TÒPICO 2% | UNGUENTO TOPICO | MUPIROCINA | Vigente |

Se muestran los 5 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

<!-- review:begin co-lic-20261124b-mupirocin-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Fabricante: MEGALABS COLOMBIA S.A.S." Eliminado: describía la tabla de registros anterior (número de filas, un solo titular o fabricante, o registros que no se mostraban), reemplazada por la tabla generada a partir de los datos del INVIMA (Código Único de Medicamentos, datos al 2026-11-23). Los registros, titulares y estados actuales están en la tabla de Información de Mercado en Colombia y en el Resumen rápido. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261124b-mupirocin-1 -->

---

<!-- review:begin co-lf-20261225-mupirocin-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Mupirocin los datos contienen 5 registro(s): 5 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | UNGUENTO TOPICO | 4 |
| Forma farmacéutica | CREMA TOPICA | 1 |
| Titular del registro | MEGALABS COLOMBIA S.A.S | 1 |
| Titular del registro | PHARMADERM S.A. | 1 |
| Titular del registro | LABORATORIOS BUSSIÉ S.A. | 1 |
| Titular del registro | DERMAPLUS S.A.S. | 1 |
| Titular del registro | INNOVEX INTERNATIONAL S.A.S | 1 |
| Descripción ATC | MUPIROCINA | 4 |
| Descripción ATC | MOMETASONE | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 5 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-mupirocin-1 -->

## Consideraciones de Seguridad

- **Enfermedades con contraindicación según el grafo de conocimiento (TxGNN/PrimeKG, no del prospecto):** dermatitis.
- **Interacciones farmacológicas:** se identificaron 118 posibles interacciones en la base consultada, pero ninguna tiene nivel de gravedad clasificado (todas "desconocido"). Entre las listadas figuran calcitriol, clotrimazol, morfina, metformina, pantoprazol, omeprazol, sucralfato, vancomicina, lactulosa, triamcinolona, prednisona y simvastatina. No deben interpretarse como interacciones clínicamente relevantes sin verificación adicional.

Para advertencias y contraindicaciones del producto, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción no cuenta con ensayos clínicos ni literatura (nivel L5), y la mupirocina tópica no alcanza concentraciones terapéuticas en el espacio pleural, donde el tratamiento estándar es drenaje y antibióticos sistémicos.

<!-- review:begin co-lic-20261105-mupirocin-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción no cuenta con ensayos clínicos ni literatura (nivel L5), y la mupirocina tópica no alcanza concentraciones terapéuticas en el espacio pleural, donde el tratamiento estándar es drenaje y antibióticos sistémicos. Además, el único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-mupirocin-1 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción confirmados desde DrugBank.
- Prospecto del INVIMA con advertencias y contraindicaciones, necesario para el tamizaje de seguridad.
- Evidencia preclínica o clínica que demuestre una vía de administración viable y concentraciones efectivas en el sitio de infección.
- Evaluación de compatibilidad de vía de administración (actualmente pendiente) y de similitud con la indicación original.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Además, el único registro sanitario en Colombia está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Pirnuo (mupirocin) prescribing information, Glenmark Pharmaceuticals Inc., USA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=89c43f7b-1a88-45bf-a356-07518d4e7870) |
| 2026-11-24 | Eliminado: "Fabricante: MEGALABS COLOMBIA S.A.S." | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 5 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

