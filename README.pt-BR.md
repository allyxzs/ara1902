<p align="center"><img src="assets/demo.gif" alt="ARA 1902 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1902 logo" width="120"></p>

# ARA 1902 — Guardião da Despensa

**Estoque da despensa, validades e faltas para comprar — honestos na sua prateleira.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1902/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1902 acompanha itens da despensa com quantidade, unidade, estoque mínimo, categoria, preço unitário e validade em relação a um dia de referência. Marca itens vencidos e vencendo, estoque baixo, o valor em risco, e monta a lista de compras com o déficit exato — itens vencidos entram para reposição no nível mínimo.

- Prateleira de despensa com potes por nível de enchimento, agrupados por categoria
- Marcas de vencido / vencendo (7 dias) / estoque baixo por item
- Lista de compras com déficits exatos, vencidos repostos
- Valor em risco do estoque vencendo
- Trilíngue EN (padrão) / PT / ES, CLI + API JSON local, zero dependências

## Interface

![ARA 1902](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. Só biblioteca padrão. (Python)

```bash
./bin/ara1902 demo
./bin/ara1902 check exemplo/despensa.json
./bin/ara1902 grafico assets/grafico.svg
./bin/ara1902 serve   # http://127.0.0.1:19020
make check
```

## Demo determinística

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

## Exemplo de entrada

[`exemplo/despensa.json`](exemplo/despensa.json) — dados fictícios e fixos (data de referência 2026-12-18), totalmente offline.

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1902","porta":19020}` — verificação de saúde |
| GET | `/api/demo` | resumo da demo determinística |
| POST | `/api/check` | análise principal (corpo JSON) |

## Testes

```bash
make check
```

## Privacidade

Local-first: o servidor escuta só em `127.0.0.1:19020`, sem rede externa, sem CDN, sem telemetria. Seus dados nunca saem da sua máquina.

## Limites honestos

Limites honestos: ele só sabe as quantidades e datas que você digita — não vê sua prateleira, não cheira nada nem julga se um alimento ainda é seguro. Validade não é garantia em nenhum sentido: na dúvida sobre segurança, descarte, e siga orientações oficiais de segurança alimentar e o rótulo. Não substitui orientação profissional.

## Licença

MIT — Copyright (c) 2026 allyxzs. Veja [LICENSE](LICENSE).
