class RiskEngine:
    def __init__(self):
        self.risks = {}

    def evaluate(self, entity: dict):
        eid = entity["id"]
        etype = entity["type"]
        attrs = entity.get("attributes", {})

        score = 1.0
        reasons = []

        if etype in {"email", "phone"}:
            score += 4.0
            reasons.append("Highly sensitive identifier")

        if attrs.get("contains_number"):
            score += 0.8

        if attrs.get("contains_special"):
            score += 0.5

        sensitivity = attrs.get("sensitivity")
        if sensitivity == "high":
            score += 1.5
        elif sensitivity == "medium":
            score += 0.7

        self.risks[eid] = {
            "score": round(score, 2),
            "reasons": reasons
        }

    def export(self):
        return dict(self.risks)