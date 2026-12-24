# Informe: puntos e histogramas del piloto Express (Práctica 4b-bis)

**Para:** Gerencia de RetailAndina S.A. · **De:** Equipo de Business Intelligence · **Fecha:** 23/12/2026

## Resumen ejecutivo

Las ventas diarias del piloto (24/10 a 22/11/2026) tienen dos modas porque mezclan dos grupos: los días laborables (mediana USD 1573,5) y los fines de semana (mediana USD 2470,5), separados por USD 897. Antes de escalar el formato, gerencia debe planificar cada tipo de día por separado y confirmar la causa de los días extremos, en especial la caída a USD 320 en El Batán.

## 1. Datos y verificación

| Registros | Tiendas | Días por tienda | Laborables | Fin de semana | Faltantes |
|---:|---:|---:|---:|---:|---:|
| 120 | 4 | 30 | 80 | 40 | 0 |

La cobertura igual (las mismas 30 fechas, con 20 laborables y 10 de fin de semana por tienda) permite comparar las tiendas sin que el calendario favorezca a ninguna.

## 2. Tabla resumen (USD)

| Tienda | n | Media | Mediana | Desv. est. | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|---:|
| Samborondón | 30 | 2115,3 | 1858,0 | 547,5 | 1566 | 3781 |
| Cumbayá | 30 | 1999,3 | 1780,0 | 456,5 | 1445 | 2738 |
| El Inca | 30 | 1789,0 | 1589,5 | 440,4 | 1274 | 2558 |
| El Batán | 30 | 1569,7 | 1482,0 | 503,4 | 320 | 2472 |

| Tipo de día | n | Media | Mediana | Desv. est. | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|---:|
| Laborable | 80 | 1583,1 | 1573,5 | 242,7 | 1025 | 2534 |
| Fin de semana | 40 | 2438,8 | 2470,5 | 473,3 | 320 | 3781 |
| **Todos** | 120 | 1868,3 | 1731,5 | 525,9 | 320 | 3781 |

Samborondón tiene la mediana más alta (USD 1858) y El Batán la más baja (USD 1482). Las medianas de laborable y fin de semana se separan USD 897 (57 %). Ante días atípicos la mediana es más estable que la media, porque depende del orden de los datos y no de la magnitud de los extremos.

## 3. Gráficos de puntos

<img src="figuras/puntos_ventas_tienda.png" alt="Puntos por tienda" width="49%"> <img src="figuras/puntos_ventas_tipo_dia.png" alt="Puntos por tipo de día" width="49%">

**Por tienda:** las medianas bajan de USD 1858 (Samborondón) a USD 1482 (El Batán). Cada tienda muestra dos concentraciones y algunos puntos aislados (320, 3377 y 3781) que una barra de promedios escondería.

**Por tipo de día:** la banda laborable se concentra entre USD 1000 y 2000, y la de fin de semana entre USD 2000 y 2750. Se separan del patrón el laborable de USD 2534 (Cumbayá) y los fines de semana de USD 320, 3377 y 3781.

## 4. Histogramas y elección de intervalos

Los tres usan los mismos límites: de USD 320 a 3781.

<img src="figuras/hist_bins10.png" alt="10 intervalos" width="49%"> <img src="figuras/hist_bins20.png" alt="20 intervalos" width="49%">
<img src="figuras/hist_bins40.png" alt="40 intervalos" width="49%">

| Intervalos (ancho) | Lectura | Problema |
|------------|--------------------|--------------------|
| 10 (USD 346) | Dos modas, con 42 y 25 días, y un valle de 11 | Demasiado grueso: un solo intervalo reúne 42 de 120 días |
| 20 (USD 173) | Dos modas, con 26 y 15 días, y un valle de 4; extremos aislados | Quedan intervalos vacíos en las colas |
| 40 (USD 87) | Las dos modas en forma de dientes de sierra | Ruido: conteos contiguos de 9, 1 y 15 |

**Elegidos: 20 intervalos.** Separan con claridad las dos modas (26 y 15 días frente a 4 en el valle) sin los saltos artificiales que aparecen con 40.

**10 intervalos:** muestra la forma gruesa, con concentraciones entre USD 1012 y 1704 (42 días) y entre USD 2397 y 2743 (25 días). **40 intervalos:** fragmenta la distribución en picos y huecos (9, 1 y 15 días vecinos) que no aportan una lectura nueva, por eso se descarta.

**20 intervalos:** la media (USD 1868) supera a la mediana (USD 1732) en USD 137. La causa principal es la mezcla: el grupo de fin de semana, más alto, desplaza la media. Sin los extremos 320, 3377 y 3781 la brecha sigue siendo de USD 128. La media general no representa bien a ninguno de los dos grupos.

## 5. Histograma por tipo de día

<img src="figuras/hist_por_tipo_dia.png" alt="Histograma por tipo de día" width="62%">

Los laborables forman una sola montaña alrededor de USD 1574, con un valor aislado en 2534. Los fines de semana se concentran alrededor de USD 2470, con extremos a ambos lados. La forma bimodal del gráfico general no es una propiedad de cada día: resulta de mezclar dos grupos con centros distintos. **Un histograma puede mezclar dos grupos: sepáralos antes de interpretar.**

## 6. Días atípicos

Criterio: fuera de 1,5 veces el rango intercuartílico de su tipo de día (laborable: 1033 a 2170; fin de semana: 1865 a 3052). Las explicaciones son hipótesis por confirmar con cada tienda.

| Fecha | Tienda | Tipo de día | USD | Clientes | Explicación plausible |
|------|--------|--------|----:|----:|------------------------------------|
| Dom 15/11 | El Batán | Fin de semana | 320 | 8 | Cierre parcial o falla operativa: las otras tiendas vendieron de 2473 a 2735 |
| Sáb 21/11 | Samborondón | Fin de semana | 3781 | 103 | Promoción o evento local que elevó la afluencia |
| Dom 01/11 | Samborondón | Fin de semana | 3377 | 94 | Alta afluencia por feriado de noviembre o promoción |
| Vie 06/11 | Cumbayá | Laborable | 2534 | 62 | Promoción, aniversario o evento cercano |
| Jue 19/11 | El Batán | Laborable | 1025 | 30 | Baja afluencia; apenas bajo el límite, puede ser variación normal |

Sí hay valores altos que son normales en su grupo: USD 2738 (Cumbayá, sábado 14/11) es el tercero más alto del total, pero está dentro del rango de un fin de semana. En cambio, USD 2534 no destaca en el total y sí es atípico para un laborable.

## 7. Interpretación para gerencia

Las ventas diarias se distribuyen en dos grupos: laborables cerca de USD 1574 y fines de semana cerca de USD 2470. Se salen del patrón el 15/11 (320), el 21/11 (3781), el 01/11 (3377) y el 06/11 (2534). Antes de escalar, conviene fijar metas, inventario y personal por tipo de día, y registrar promociones, cierres e incidentes para explicar los extremos.
