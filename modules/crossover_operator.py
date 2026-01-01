"""Crossover Operator - Combine symbolic systems"""
from .base import LlamaClient

class CrossoverOperator:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = """Expert in combining symbolic systems to create hybrid formalisms."""

    def crossover(self, system1: str, system2: str) -> str:
        prompt = f"""Combine symbolic systems:\nSystem 1: {system1}\nSystem 2: {system2}\n
Produce: 1. Compatible Elements 2. Conflict Resolution 3. Hybrid Symbols 4. Combined Rules
5. Unified Semantics 6. Emergent Properties 7. Consistency Check 8. Offspring Variants"""
        return self.client.generate(prompt, self.system_prompt)
