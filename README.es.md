<p align="center"><img src="assets/demo.gif" alt="ARA 1902 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1902 logo" width="120"></p>

# ARA 1902 — Guardián de la Despensa

**Existencias de la despensa, caducidades y faltantes de compra — honestos en tu estante.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1902/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1902 sigue artículos de la despensa con cantidad, unidad, existencias mínimas, categoría, precio unitario y caducidad frente a un día de referencia. Marca artículos caducados y por caducar, existencias bajas, el valor en riesgo, y arma la lista de compras con el déficit exacto: los caducados se reponen a su nivel mínimo.

- Estante de despensa con frascos por nivel de llenado, agrupados por categoría
- Marcas de caducado / por caducar (7 días) / existencias bajas por artículo
- Lista de compras con déficits exactos, caducados repuestos
- Valor en riesgo de las existencias por caducar
- Trilingüe EN (predeterminado) / PT / ES, CLI + API JSON local, cero dependencias

## Interfaz

![ARA 1902](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Solo biblioteca estándar. (Python)

```bash
./bin/ara1902 demo
./bin/ara1902 check exemplo/despensa.json
./bin/ara1902 grafico assets/grafico.svg
./bin/ara1902 serve   # http://127.0.0.1:19020
make check
```

## Demo determinista

```text
ARA 1902 — Pantry Inventory Keeper (demo, 2026-12-18)
today 2026-12-18 · 10 items · 1 expired · 3 expiring · 3 low · value at risk 57.00
yogurt                4 un  min 2        -3 d       expired      value   12.00
milk                  2 l   min 2        2 d        expiring     value   11.00
pasta                 2 kg  min 1        6 d        expiring     value   14.00
coffee              500 g   min 500      7 d        expiring     value   20.00
flour               800 g   min 1000     54 d       ok+low       value    4.80
beans                 1 kg  min 2        87 d       ok+low       value    8.00
rice                  4 kg  min 2        194 d      ok           value   24.00
canned tomato         3 un  min 4        245 d      ok+low       value   18.00
olive oil             1 l   min 1        257 d      ok           value   32.00
sugar                 1 kg  min 1        348 d      ok           value    4.50
shopping: yogurt 2 un (expired), flour 200 g (low), beans 1 kg (low), canned tomato 1 un (low)
```

## Ejemplo de entrada

[`exemplo/despensa.json`](exemplo/despensa.json) — datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión.

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1902","porta":19020}` — comprobación de salud |
| GET | `/api/demo` | resumen de la demo determinista |
| POST | `/api/check` | análisis principal (cuerpo JSON) |

## Pruebas

```bash
make check
```

## Privacidad

Local-first: el servidor escucha solo en `127.0.0.1:19020`, sin red externa, sin CDN, sin telemetría. Tus datos nunca salen de tu máquina.

## Límites honestos

Límites honestos: solo sabe las cantidades y fechas que escribes: no ve tu estante, no huele nada ni juzga si un alimento sigue siendo seguro. La caducidad no es garantía en ningún sentido: ante la duda sobre seguridad, deséchalo y sigue las guías oficiales de seguridad alimentaria y la etiqueta. No sustituye el consejo profesional.

## Licencia

MIT — Copyright (c) 2026 allyxzs. Ver [LICENSE](LICENSE).
