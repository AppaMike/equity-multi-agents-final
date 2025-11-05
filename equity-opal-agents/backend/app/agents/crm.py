from typing import Dict, Any
from .base import Agent

class CRMAgent(Agent):
    def handle(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        text = (payload.get("text") or "").lower()

        # Simulación de extraer dealer/cliente del mensaje
        dealer = None
        for prefix in ["dealer ", "dealer:", "partner ", "cliente ", "client "]:
            if prefix in text:
                dealer = text.split(prefix)[-1].split()[0]

        result = {
            "dealer": dealer or "No especificado",
            "status": "Onboarding en curso",
            "pending_items": [
                "Firma de MSA",
                "KYC del dealer",
                "Carga de 2 contratos de muestra"
            ],
            "notes": "Si el dealer no completa documentos en 72h, enviar seguimiento automático."
        }

        return {
            "agent": self.name,
            "type": "crm",
            "input": text,
            "result": result
        }
