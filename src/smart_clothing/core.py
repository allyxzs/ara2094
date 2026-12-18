"""Smart Clothing Futures Planner core: heating, sensing, wash life."""
VERSION = "1.0.0"
PORT = 20940

def runtime_hours(g):
    """Heating runtime: battery energy divided by heater power."""
    return g["batteryWh"] / g["heatingW"] if g.get("heatingW", 0) > 0 else 0.0

def wash_remaining(g):
    return max(0, g.get("washLimit", 50) - g["washCycles"])

def garment_score(g):
    limit = g.get("washLimit", 50)
    durability = wash_remaining(g) / limit * 100 if limit else 0
    heat = min(100.0, runtime_hours(g) * 12.5)  # 8h of heat = full marks
    sensing = min(100, g["sensors"] * 20)
    return 0.4 * durability + 0.3 * heat + 0.3 * sensing

def validate(garments):
    if not isinstance(garments, list) or not garments:
        raise ValueError("garments must be a non-empty array")
    for i, g in enumerate(garments):
        if not isinstance(g, dict) or not str(g.get("name", "")).strip():
            raise ValueError(f"garments[{i}].name is required")
        for k in ("heatingW", "batteryWh", "sensors", "washCycles"):
            if not isinstance(g.get(k), (int, float)) or g[k] < 0:
                raise ValueError(f"garments[{i}].{k} must be a number >= 0")
        if g.get("washLimit", 50) <= 0:
            raise ValueError(f"garments[{i}].washLimit must be > 0")

def plan(garments):
    validate(garments)
    items, flags = [], []
    for g in garments:
        items.append({"name": g["name"], "score": round(garment_score(g), 1),
                      "detail": f"heat {runtime_hours(g):.1f}h · {g['sensors']} sensors · {wash_remaining(g)} washes left"})
        if wash_remaining(g) <= 5:
            flags.append(f"{g['name']}: only {wash_remaining(g)} washes left — plan gentle cycle / retirement")
        if g.get("heatingW", 0) > 0 and runtime_hours(g) < 4:
            flags.append(f"{g['name']}: heating runtime {runtime_hours(g):.1f}h under 4h — bigger battery or lower heat")
        if g["sensors"] > 0 and not g.get("waterResist", False):
            flags.append(f"{g['name']}: sensors without water resistance — keep dry, remove electronics before washing")
    items.sort(key=lambda it: -it["score"])
    return {"score": round(sum(it["score"] for it in items) / len(items), 1),
            "items": items, "flags": flags,
            "summary": {"garments": len(garments),
                        "avgHeatHours": round(sum(runtime_hours(g) for g in garments) / len(garments), 1)}}

def demo_garments():
    return [
        {"name": "Aurora Heat Jacket", "heatingW": 12, "batteryWh": 96, "sensors": 4, "washCycles": 18, "washLimit": 60, "waterResist": True},
        {"name": "Pulse Training Shirt", "heatingW": 0, "batteryWh": 20, "sensors": 6, "washCycles": 42, "washLimit": 50, "waterResist": False},
        {"name": "Glacier Socks", "heatingW": 4, "batteryWh": 16, "sensors": 1, "washCycles": 8, "washLimit": 40, "waterResist": True},
        {"name": "Metro Commuter Coat", "heatingW": 18, "batteryWh": 60, "sensors": 3, "washCycles": 47, "washLimit": 50, "waterResist": True},
    ]

def chart_svg(result):
    h = 90 + len(result["items"]) * 54
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 {h}" font-family="system-ui,sans-serif">',
           f'<rect width="860" height="{h}" rx="24" fill="#0d0f1e"/>',
           '<text x="36" y="48" fill="#818cf8" font-size="26" font-weight="700">Smart Clothing Futures Planner — garment scores</text>']
    for i, it in enumerate(result["items"]):
        y = 86 + i * 54
        out.append(f'<text x="36" y="{y + 18}" fill="#f4f4f5" font-size="17">{it["name"]}</text>')
        out.append(f'<rect x="280" y="{y}" width="480" height="22" rx="11" fill="#ffffff1a"/>')
        out.append(f'<rect x="280" y="{y}" width="{it["score"] * 4.8:.1f}" height="22" rx="11" fill="#818cf8"/>')
        out.append(f'<text x="772" y="{y + 18}" fill="#818cf8" font-size="17" font-weight="700">{it["score"]:.1f}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
