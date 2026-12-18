# Smart Clothing Futures Planner · ARA 2094

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**E-têxteis que aquecem, sentem e sobrevivem à lavagem.**

Um planejador local para roupas inteligentes: autonomia de aquecimento a partir de bateria e watts do aquecedor, cobertura de sensores, vida de lavagem restante dos circuitos tecidos e alertas para peças perto do limite de lavagens, autonomia curta de calor ou sensores sem resistência à água.

![print](assets/print.png)

## O que faz

- Autonomia de aquecimento em horas (batteryWh / heatingW)
- Vida de lavagem restante contra o limite de cada peça
- Nota de cobertura de sensores e cautela com resistência à água
- Demo determinística e gráfico SVG gerado pelo próprio código
- Interface trilíngue (EN/PT/ES), painel índigo de circuito tecido

## Demo e exemplo

```bash
./bin/ara2094 demo
./bin/ara2094 plan exemplo/pecas.json
./bin/ara2094 grafico assets/grafico.svg
./bin/ara2094 serve   # http://127.0.0.1:20940
```

A demo fixa offline planeja quatro peças fictícias (Aurora Heat Jacket, Pulse Training Shirt, Glacier Socks, Metro Commuter Coat) (nota da demo: **51.1**).

```json
{
  "garments": [
    {
      "name": "Aurora Heat Jacket",
      "heatingW": 12,
      "batteryWh": 96,
      "sensors": 4,
      "washCycles": 18,
      "washLimit": 60,
      "waterResist": true
    },
    {
      "name": "Pulse Training Shirt",
      "heatingW": 0,
      "batteryWh": 20,
      "sensors": 6,
      "washCycles": 42,
      "washLimit": 50,
      "waterResist": false
    }
  ]
}
```

![grafico](assets/grafico.svg)

## API

- `GET /api/health` → `{"ok":true,"agente":"ara2094","porta":20940}`
- `GET /api/demo`
- `POST /api/plan` — corpo `{"garments":[...]}` → nota do guarda-roupa, itens por peça e alertas

## Como rodar

Python 3.10+, só biblioteca padrão.

```bash
make check
make serve
```

## Testes

`make check` roda a suíte unittest (matemática do núcleo, alertas de lavagem/autonomia, API HTTP, paridade de chaves i18n, links dos READMEs), regenera o gráfico e compara, e executa demo + plano do exemplo.

## Privacidade

Escuta só em 127.0.0.1:20940. Sem rede externa, telemetria ou contas.

## Limites honestos

Uma heurística de planejamento, não instruções de cuidado do fabricante nem avaliação de segurança elétrica. Siga sempre a etiqueta da peça para lavar, carregar e usar o aquecimento; baterias ou elementos de aquecimento danificados devem ser aposentados, não contornados no plano.

## Licença

MIT © 2026 allyxzs
