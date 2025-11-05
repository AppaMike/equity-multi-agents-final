from typing import Dict, Any, List

from ..agents.conductor import ConductorAgent
from ..agents.planner import PlannerAgent
from ..agents.permits import PermitsAgent
from ..agents.crm import CRMAgent
from ..agents.inventory import InventoryAgent
from ..agents.tech_gpt import TechGPTAgent
from ..agents.post_installation import PostInstallationAgent

# Cambia a True si quieres modo debug (ver agentes, rutas, etc)
DEBUG_MODE = False


class Orchestrator:
    def __init__(self):
        self.registry = {
            "conductor": ConductorAgent("ConductorAgent", "Director Maestro"),
            "planner": PlannerAgent("PlannerAgent", "Planificador táctico"),
            "permits": PermitsAgent("PermitsAgent", "Permisos AHJ / PTO"),
            "crm": CRMAgent("CRMAgent", "Dealer onboarding"),
            "inventory": InventoryAgent("InventoryAgent", "Inventario y logística"),
            "tech_gpt": TechGPTAgent("TechGPTAgent", "Especialista técnico solar"),
            "post_installation": PostInstallationAgent("PostInstallationAgent", "Monitoreo post instalación"),
        }

    def run(self, text: str, session_id: str = "default") -> Dict[str, Any]:

        # 1) Conductor analiza intención
        conductor_output = self.registry["conductor"].handle({"text": text})

        # Si conductor pide más información, respondemos elegante
        if conductor_output.get("needs_more_info"):
            return {
                "final": conductor_output.get("response", "¿Podrías darme más contexto?")
            }

        # 2) Planner decide agentes
        planner_output = self.registry["planner"].handle({"text": text})
        routes: List[str] = planner_output.get("routes", [])

        partials = []
        for r in routes:
            if r in self.registry:
                out = self.registry[r].handle({"text": text})
                partials.append(out)

        # 3) Si ningún agente respondió algo útil
        if not partials:
            return {
                "final": conductor_output.get("response", "Estoy listo — dime más detalles.")
            }

        # 4) Construir respuesta para usuario final
        combined = []
        for p in partials:
            answer = p.get("result") or p.get("answer")
            if answer:
                combined.append(answer)

        final_text = "\n".join(combined)

        # ✅ Modo debug opcional (ingeniero)
        if DEBUG_MODE:
            return {
                "conductor": conductor_output,
                "planner": planner_output,
                "routes": routes,
                "partials": partials,
                "final": final_text
            }

        # ✅ Respuesta limpia para cliente
        return {
            "final": final_text
        }
