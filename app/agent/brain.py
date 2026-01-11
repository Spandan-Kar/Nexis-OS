import re
from app.intelligence.entities import Entity


class IntelligenceBrain:
    def __init__(self, graph, memory, risk_engine):
        self.graph = graph
        self.memory = memory
        self.risk_engine = risk_engine

    def process_text(self, text: str):
        entity = Entity.from_text(text)
        self._register_entity(entity)

    def process_image(self, image):
        meta = Entity.from_image(image)
        if meta:
            self._register_entity(meta)

    def _register_entity(self, entity: dict):
        self.graph.add_entity(entity)
        self.memory.remember(entity["id"])
        self.risk_engine.evaluate(entity)

        # co-occurrence relationships
        for existing in self.graph.entities:
            if existing != entity["id"]:
                self.graph.add_relationship(
                    existing, entity["id"], "co_occurrence"
                )

    def intelligence_summary(self):
        return {
            "entities": self.graph.export_entities(),
            "relationships": self.graph.export_relationships(),
            "risk_overview": self.risk_engine.export(),
            "timeline": self.graph.export_timeline()
        }