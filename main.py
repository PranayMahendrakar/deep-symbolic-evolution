#!/usr/bin/env python3
"""
Deep Symbolic Evolution Engine - Evolve novel symbolic systems
Author: Pranay M
"""
import sys
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, Confirm
from rich.markdown import Markdown

from modules import (SymbolGenerator, ConceptMapper, AxiomEvolver, AlgebraSynthesizer,
                     LogicDesigner, TransformationEngine, FitnessEvaluator, MutationOperator,
                     CrossoverOperator, TheoremProver, ApplicationFinder)

console = Console()

def display_banner():
    console.print(Panel("""
╔═══════════════════════════════════════════════════════════════╗
║         🔣 DEEP SYMBOLIC EVOLUTION ENGINE 🔣                   ║
║        Evolving Mathematics Beyond Human Limits                ║
╚═══════════════════════════════════════════════════════════════╝
    """, style="bold magenta"))

def display_menu():
    table = Table(title="Evolution Modules", show_header=True, header_style="bold cyan")
    table.add_column("Option", style="bold yellow", width=8)
    table.add_column("Module", style="bold white", width=25)
    table.add_column("Description", style="dim")
    tools = [("1", "Symbol Generator", "Generate novel symbols"), ("2", "Concept Mapper", "Map concepts to symbols"),
             ("3", "Axiom Evolver", "Evolve axiom systems"), ("4", "Algebra Synthesizer", "Create new algebras"),
             ("5", "Logic Designer", "Design novel logics"), ("6", "Transform Engine", "Transform between systems"),
             ("7", "Fitness Evaluator", "Evaluate systems"), ("8", "Mutation Operator", "Mutate systems"),
             ("9", "Crossover Operator", "Combine systems"), ("10", "Theorem Prover", "Prove theorems"),
             ("11", "Application Finder", "Find applications"), ("12", "Full Evolution", "Complete evolution cycle"),
             ("0", "Exit", "Exit")]
    for opt, tool, desc in tools:
        table.add_row(opt, tool, desc)
    console.print(table)

def main():
    display_banner()
    try:
        SymbolGenerator()
        console.print("[green]✓ Connected to Llama[/green]\n")
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")
        sys.exit(1)
    
    while True:
        display_menu()
        choice = Prompt.ask("\nSelect", choices=[str(i) for i in range(13)])
        try:
            if choice == "0": break
            elif choice == "1":
                domain = Prompt.ask("Concept domain")
                result = SymbolGenerator().generate_symbol_system(domain)
                console.print(Panel(Markdown(result), title="Generated Symbols", border_style="magenta"))
            elif choice == "2":
                concept = Prompt.ask("Concept to map")
                result = ConceptMapper().map_concept(concept)
                console.print(Panel(Markdown(result), title="Concept Mapping", border_style="blue"))
            elif choice == "3":
                domain = Prompt.ask("Domain for axioms")
                result = AxiomEvolver().evolve_axioms(domain)
                console.print(Panel(Markdown(result), title="Evolved Axioms", border_style="green"))
            elif choice == "4":
                props = Prompt.ask("Desired properties")
                result = AlgebraSynthesizer().synthesize_algebra(props)
                console.print(Panel(Markdown(result), title="Synthesized Algebra", border_style="cyan"))
            elif choice == "5":
                reqs = Prompt.ask("Logic requirements")
                result = LogicDesigner().design_logic(reqs)
                console.print(Panel(Markdown(result), title="Designed Logic", border_style="yellow"))
            elif choice == "6":
                src, tgt = Prompt.ask("Source system"), Prompt.ask("Target system")
                expr = Prompt.ask("Expression")
                result = TransformationEngine().transform(src, tgt, expr)
                console.print(Panel(Markdown(result), title="Transformation", border_style="orange1"))
            elif choice == "7":
                system = Prompt.ask("System to evaluate")
                result = FitnessEvaluator().evaluate_fitness(system)
                console.print(Panel(Markdown(result), title="Fitness Evaluation", border_style="red"))
            elif choice == "8":
                system = Prompt.ask("System to mutate")
                result = MutationOperator().mutate(system)
                console.print(Panel(Markdown(result), title="Mutations", border_style="purple"))
            elif choice == "9":
                s1, s2 = Prompt.ask("System 1"), Prompt.ask("System 2")
                result = CrossoverOperator().crossover(s1, s2)
                console.print(Panel(Markdown(result), title="Crossover", border_style="white"))
            elif choice == "10":
                system, stmt = Prompt.ask("System"), Prompt.ask("Statement")
                result = TheoremProver().prove(system, stmt)
                console.print(Panel(Markdown(result), title="Proof", border_style="green"))
            elif choice == "11":
                system = Prompt.ask("System")
                result = ApplicationFinder().find_applications(system)
                console.print(Panel(Markdown(result), title="Applications", border_style="blue"))
            elif choice == "12":
                domain = Prompt.ask("Evolution domain")
                console.print("\n[yellow]Running full evolution cycle...[/yellow]")
                results = []
                results.append(("Symbols", SymbolGenerator().generate_symbol_system(domain)))
                results.append(("Axioms", AxiomEvolver().evolve_axioms(domain)))
                results.append(("Mutations", MutationOperator().mutate(domain)))
                results.append(("Fitness", FitnessEvaluator().evaluate_fitness(domain)))
                results.append(("Applications", ApplicationFinder().find_applications(domain)))
                report = "\n\n".join([f"## {t}\n{c}" for t,c in results])
                console.print(Panel(Markdown(report[:3500]+"..."), title="Evolution Report", border_style="bold magenta"))
                if Confirm.ask("Save?"): open(f"evolution_{domain[:15]}.md",'w').write(report)
        except Exception as e:
            console.print(f"[red]Error: {e}[/red]")
        console.print()

if __name__ == "__main__":
    main()
