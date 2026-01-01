"""Fitness Evaluator - Evaluate symbolic system fitness"""
from .base import LlamaClient

class FitnessEvaluator:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = """Expert in evaluating symbolic systems for expressiveness, computability, and utility."""

    def evaluate_fitness(self, system: str, criteria: str = "") -> str:
        prompt = f"""Evaluate symbolic system fitness:\nSystem: {system}\nCriteria: {criteria if criteria else "Standard"}\n
Assess: 1. Expressiveness 2. Composability 3. Computability 4. Learnability 5. Parsimony
6. Extensibility 7. Semantic Clarity 8. Novel Capabilities 9. Overall Score 10. Improvement Suggestions"""
        return self.client.generate(prompt, self.system_prompt)
