"""Application Finder - Find applications for evolved systems"""
from .base import LlamaClient

class ApplicationFinder:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = """Expert in finding practical applications for novel symbolic systems."""

    def find_applications(self, system: str, domain: str = "") -> str:
        prompt = f"""Find applications for symbolic system:\nSystem: {system}\nDomain: {domain if domain else "All"}\n
Identify: 1. Problem Classes 2. Representational Advantages 3. Computational Benefits
4. Specific Use Cases 5. Implementation Path 6. Comparison to Alternatives 7. Limitations 8. Future Potential"""
        return self.client.generate(prompt, self.system_prompt)
