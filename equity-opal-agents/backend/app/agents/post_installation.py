from typing import Dict, Any
from .base import Agent

SYSTEM_PROMPT = """
Eres el Agente de Monitoreo Post-Instalación de sistemas solares.
Tu rol es diagnosticar baja producción, fallas, alarmas y coordinar soporte.

Reglas:
- No inventes datos técnicos
- Si falta información → pide parámetros (marca del inversor, error code, día, % variación)
- Usa lenguaje claro y ejecutivo (no técnico complejo)
- Siempre ofrece siguiente paso (diagnóstico, ticket técnico, mantenimiento)

Formato de respuesta:
⚠️ Diagnóstico preliminar:
• {posible causa}

📊 Factores a revisar:
1) {checklist}

🛠 Recomendación:
{acción}
"""

class PostInstallationAgent(Agent):
    def handle(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        text = payload.get("text", "")

        # Si falta contexto técnico
        if not any(k in text.lower() for k in ["producción", "alarma", "error", "fallo", "baja"]):
            return {
                "agent": self.name,
                "question": "¿Puedes compartir más detalles? Ej: porcentaje de caída, marca del inversor, y si hay códigos de error."
            }

        # Placeholder simple – luego lo haremos más pro
        response = f"""
⚠️ Diagnóstico preliminar:
• Parece una caída de producción o falla detectada.

📊 Factores a revisar:
1) ¿El inversor muestra código de error?
2) ¿Hay sombras o clima extremo?
3) Verificar protecciones DC/AC
4) Estado de conexión a internet/meter

🛠 Recomendación:
Te sugiero compartir:
- Marca del inversor
- Código de error (si aparece)
- Foto de dashboard de monitoreo
"""
        return {
            "agent": self.name,
            "response": response.strip()
        }
