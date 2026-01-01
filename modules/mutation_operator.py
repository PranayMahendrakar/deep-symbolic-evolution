"""Mutation Operator - Generate symbolic system mutations"""
from .base import LlamaClient

class MutationOperator:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = """Expert in generating meaningful variations of symbolic systems."""

    def mutate(self, system: str, mutation_type: str = "all") -> str:
        prompt = f"""Generate mutations for symbolic system:\nSystem: {system}\nMutation Type: {mutation_type}\n
Generate: 1. Symbol Mutations 2. Rule Mutations 3. Axiom Mutations 4. Structure Mutations
5. Semantic Mutations 6. Validity Check 7. Novelty Assessment 8. Promising Variants"""
        return self.client.generate(prompt, self.system_prompt)
