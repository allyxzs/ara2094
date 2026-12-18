# Smart Clothing Futures Planner · ARA 2094

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**E-textiles que calientan, sienten y sobreviven al lavado.**

Un planificador local para ropa inteligente: autonomía de calefacción desde la batería y los vatios del calefactor, cobertura de sensores, vida de lavado restante de los circuitos tejidos y alertas para prendas cerca de su límite de lavados, autonomía corta de calor o sensores sin resistencia al agua.

![print](assets/print.png)

## Qué hace

- Autonomía de calefacción en horas (batteryWh / heatingW)
- Vida de lavado restante contra el límite de cada prenda
- Nota de cobertura de sensores y cautela con la resistencia al agua
- Demo determinística y gráfico SVG generado por el propio código
- Interfaz trilingüe (EN/PT/ES), panel índigo de circuito tejido

## Demo y ejemplo

```bash
./bin/ara2094 demo
./bin/ara2094 plan exemplo/pecas.json
./bin/ara2094 grafico assets/grafico.svg
./bin/ara2094 serve   # http://127.0.0.1:20940
```

La demo fija sin conexión planifica cuatro prendas ficticias (Aurora Heat Jacket, Pulse Training Shirt, Glacier Socks, Metro Commuter Coat) (nota de la demo: **51.1**).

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
- `POST /api/plan` — cuerpo `{"garments":[...]}` → nota del guardarropa, ítems por prenda y alertas

## Cómo ejecutar

Python 3.10+, solo biblioteca estándar.

```bash
make check
make serve
```

## Pruebas

`make check` ejecuta la suite unittest (matemática del núcleo, alertas de lavado/autonomía, API HTTP, paridad de claves i18n, enlaces de los README), regenera el gráfico y lo compara, y ejecuta demo + plan del ejemplo.

## Privacidad

Escucha solo en 127.0.0.1:20940. Sin red externa, telemetría ni cuentas.

## Límites honestos

Una heurística de planificación, no instrucciones de cuidado del fabricante ni evaluación de seguridad eléctrica. Sigue siempre la etiqueta de la prenda para lavar, cargar y usar la calefacción; las baterías o elementos calefactores dañados deben retirarse, no rodearse en el plan.

## Licencia

MIT © 2026 allyxzs
