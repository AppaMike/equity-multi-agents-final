from typing import Dict, Any
from .base import Agent

class PermitsAgent(Agent):
    def handle(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        user_query = payload.get("text", "")
        
        result = {
            "requirements": [
                "Plano eléctrico sellado",
                "Diagrama unifilar",
                "Ficha técnica de módulos e inversor",
                "Checklist AHJ",
                "Certificado de contratista eléctrico (si aplica)"
            ],
            "eta": "Inspección en 5-7 días hábiles después de entrega completa",
            "advice": "Asegurar planos firmados y que el instalador esté licenciado si el AHJ lo requiere"
        }

        return {
            "agent": self.name,
            "type": "permisos",
            "input": user_query,
            "result": result
        }
