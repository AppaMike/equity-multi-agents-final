from typing import Dict, Any
from .base import Agent

# Inventario simulado inicial (puedes conectar ERP real luego)
STOCK = {
    "panel_450w": 120,
    "inversor_5kw": 35,
    "bateria_5kwh": 18,
    "estructura_roof": 60,
    "estructura_ground": 22
}

class InventoryAgent(Agent):
    def handle(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        text = (payload.get("text") or "").lower()

        # Detectar elemento solicitado
        item = None
        for k in STOCK:
            if k.replace("_", " ") in text:
                item = k
                break

        result = {
            "item_requested": item or "general consulta",
            "available_units": STOCK.get(item) if item else STOCK,
            "eta_restock_days": "3-5 días hábiles",
            "note": "Recomendación: reservar stock para instalaciones críticas"
        }

        return {
            "agent": self.name,
            "type": "inventory",
            "query": text,
            "result": result
        }
