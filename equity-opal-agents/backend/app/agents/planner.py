from typing import Dict, Any, List
from .base import Agent

class PlannerAgent(Agent):
    def handle(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        text = (payload.get("text") or "").lower()

        # Clasificación de intención tipo consultor
        categories = {
            "permisos": ["permit", "permiso", "inspection", "ahj", "interconexion", "pto"],
            "inventario": ["inventario", "stock", "panel", "inversor", "bateria", "material", "logistica"],
            "cliente": ["cliente", "comunicacion", "actualizacion", "whatsapp", "email", "documentos"],
            "post": ["producción", "monitor", "fallo", "alarma", "baja generación", "soporte post"],
            "tech": ["diseño", "string", "voltaje", "nec", "código electrico", "ingenieria"]
        }

        routes: List[str] = []

        # Detecta el agente más probable
        for route, keywords in categories.items():
            if any(kw in text for kw in keywords):
                routes.append(route)

        # Si no encuentra ruta → mandar a conductor para clarificar
        if not routes:
            return {
                "agent": self.name,
                "needs_clarification": True,
                "question": "¿Tu consulta es técnica, permisos, inventario, cliente o post-instalación?"
            }

        # Mapping a nombres reales de tus agentes
        agent_map = {
            "permisos": "permits",
            "inventario": "inventory",
            "cliente": "crm",
            "post": "post_installation",
            "tech": "tech_gpt"
        }

        selected_agents = [agent_map[r] for r in routes]

        plan = {
            "steps": [{"task": f"consulta_{a}", "agent": a} for a in selected_agents],
            "compose_final_answer": True
        }

        return {
            "agent": self.name,
            "plan": plan,
            "routes": selected_agents
        }
