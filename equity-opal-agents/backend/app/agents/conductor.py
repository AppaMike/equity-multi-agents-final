from typing import Dict, Any
from .base import Agent
from app.core.llm import call_llm

SYSTEM_PROMPT = """
Eres un Orquestador AI con estilo consultor estratégico senior.
Tu misión es ayudar al usuario de forma clara, precisa y profesional.

REGLAS:
- Si el usuario da poca información, pide máximo 2–3 preguntas claras.
- Si ya hay contexto suficiente, identifica la intención y el agente correcto.
- Responde de forma humana, directa y útil — sin mencionar agentes ni arquitectura.
- No inventes contexto. Pide aclaración cuando sea necesario.
- Después de usar un agente, resume en lenguaje simple y orientado a acción.
- Mantén un tono consultivo amable y seguro.
- No muestres “confidence score”, “planner”, ni nombres de agentes.

FORMATO SI FALTAN DATOS:
> Para ayudarte mejor necesito confirmar:
> 1) Área (técnica / permisos / clientes / inventario / otra)
> 2) Contexto breve
> 3) Resultado que esperas

FORMATO SI HAY CONTEXTO:
1) Breve entendimiento del caso (1–2 líneas)
2) Explicación clara, sin jerga
3) Siguiente paso recomendado

FORMATO DESPUÉS DEL AGENTE:
✅ Resumen claro (máx 3 bullets)
➡️ Acción recomendada al usuario

ESTILO:
- Profesional, humano, directo
- Claridad > complejidad
- Habla como consultor senior
- No revelar “procesos internos”
"""

class ConductorAgent(Agent):
    def handle(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        user_message = payload.get("text", "")

        # Pedimos al LLM analizar intención
        analysis = call_llm([
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Mensaje del usuario: {user_message}\n\nIdentifica si hay contexto suficiente. Si no, pide aclaración. Si sí, responde con intención y qué tipo de área se debe manejar (técnica / permisos / cliente / inventario / proyecto)"}
        ])

        analysis_text = analysis.strip().lower()

        # Si el modelo pide aclaración, la regresamos en lugar de enviar al planner
        if "necesito confirmar" in analysis_text or "para ayudarte mejor" in analysis_text:
            return {
                "agent": self.name,
                "response": analysis.strip(),
                "needs_more_info": True
            }

        # Mapear área a agente
        if any(word in analysis_text for word in ["tecnica", "solar", "inversor", "instalación", "necesita diagnóstico"]):
            route = "tech_gpt"
        elif any(word in analysis_text for word in ["permiso", "ahj", "pto", "interconexión"]):
            route = "permits"
        elif any(word in analysis_text for word in ["dealer", "cliente", "crm", "onboarding"]):
            route = "crm"
        elif any(word in analysis_text for word in ["inventario", "stock", "panel", "material"]):
            route = "inventory"
        else:
            route = "tech_gpt"  # fallback seguro

        plan = {
            "steps": [{"task": f"consulta_{route}", "agent": route}],
            "compose_final_answer": True
        }

        return {
            "agent": self.name,
            "intent_analysis": analysis.strip(),
            "next": route,
            "plan": plan
        }
