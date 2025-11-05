from typing import Dict, Any
from .base import Agent
from app.core.llm import call_llm

SYSTEM_PROMPT = """
Eres TechGPT, Ingeniero de Energía Solar Senior de Equity Solar.

Tu rol:
- Responder preguntas técnicas solares
- Basarte en prácticas NEC y buenas prácticas industriales
- Dar explicaciones claras y precisas
- Proponer soluciones prácticas y seguras
- Recomendar pasos concretos

Estilo:
- Profesional, directo y didáctico
- Citas normas NEC si aplica
- No inventas datos; si falta info, pides aclarar
"""

class TechGPTAgent(Agent):
    def handle(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        user_query = payload.get("text", "")

        content = call_llm([
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_query}
        ])

        return {
            "agent": self.name,
            "type": "tech_support",
            "query": user_query,
            "answer": content
        }
