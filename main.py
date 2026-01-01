#!/usr/bin/env python3
"""
Biomimetic Superintelligence Research Platform
AI systems incorporating principles from biological intelligence
Author: Pranay M
"""

import sys
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, Confirm
from rich.markdown import Markdown

from modules import (
    NeuralPatternAnalyzer,
    SwarmIntelligenceModeler,
    EvolutionaryCognitionEngine,
    EmbodiedIntelligenceSimulator,
    HomeostasisOptimizer,
    PredictiveProcessingEngine,
    ConsciousnessModelExplorer,
    MemoryConsolidationSystem,
    AttentionMechanismDesigner,
    IntegrationSynthesizer
)

console = Console()

def display_banner():
    banner = """
╔═══════════════════════════════════════════════════════════════╗
║      🧬 BIOMIMETIC SUPERINTELLIGENCE RESEARCH PLATFORM 🧬     ║
║         Biological Principles for Higher Cognition            ║
╚═══════════════════════════════════════════════════════════════╝
    """
    console.print(Panel(banner, style="bold green"))

def display_menu():
    table = Table(title="Research Modules", show_header=True, header_style="bold cyan")
    table.add_column("Option", style="bold yellow", width=8)
    table.add_column("Module", style="bold white", width=28)
    table.add_column("Description", style="dim")
    
    tools = [
        ("1", "Neural Pattern Analyzer", "Analyze biological neural patterns"),
        ("2", "Swarm Intelligence Modeler", "Model collective intelligence"),
        ("3", "Evolutionary Cognition", "Evolutionary approaches to cognition"),
        ("4", "Embodied Intelligence", "Physical/embodied intelligence"),
        ("5", "Homeostasis Optimizer", "Self-regulation systems"),
        ("6", "Predictive Processing", "Predictive coding models"),
        ("7", "Consciousness Explorer", "Models of consciousness"),
        ("8", "Memory Consolidation", "Biological memory systems"),
        ("9", "Attention Designer", "Biological attention mechanisms"),
        ("10", "Integration Synthesizer", "Synthesize principles"),
        ("11", "Full Research Analysis", "Comprehensive analysis"),
        ("0", "Exit", "Exit the platform")
    ]
    
    for opt, tool, desc in tools:
        table.add_row(opt, tool, desc)
    
    console.print(table)

def run_neural_analysis():
    console.print("\n[bold cyan]🧠 Neural Pattern Analysis[/bold cyan]")
    region = Prompt.ask("Enter brain region to analyze")
    species = Prompt.ask("Species", default="human")
    
    analyzer = NeuralPatternAnalyzer()
    console.print("\n[yellow]Analyzing neural patterns...[/yellow]")
    result = analyzer.analyze_neural_architecture(region, species)
    console.print(Panel(Markdown(result), title="Neural Analysis", border_style="green"))

def run_swarm_modeling():
    console.print("\n[bold cyan]🐝 Swarm Intelligence Modeling[/bold cyan]")
    organism = Prompt.ask("Organism/system to model")
    behavior = Prompt.ask("Collective behavior")
    
    modeler = SwarmIntelligenceModeler()
    console.print("\n[yellow]Modeling collective intelligence...[/yellow]")
    result = modeler.model_collective_system(organism, behavior)
    console.print(Panel(Markdown(result), title="Swarm Model", border_style="yellow"))

def run_evolutionary_analysis():
    console.print("\n[bold cyan]🧬 Evolutionary Cognition Analysis[/bold cyan]")
    ability = Prompt.ask("Cognitive ability to analyze")
    lineage = Prompt.ask("Evolutionary lineage (optional)", default="")
    
    engine = EvolutionaryCognitionEngine()
    console.print("\n[yellow]Analyzing cognitive evolution...[/yellow]")
    result = engine.analyze_cognitive_evolution(ability, lineage)
    console.print(Panel(Markdown(result), title="Evolutionary Analysis", border_style="blue"))

def run_embodied_simulation():
    console.print("\n[bold cyan]🤖 Embodied Intelligence Simulation[/bold cyan]")
    organism = Prompt.ask("Organism to study")
    capability = Prompt.ask("Embodied capability")
    
    simulator = EmbodiedIntelligenceSimulator()
    console.print("\n[yellow]Analyzing embodiment principles...[/yellow]")
    result = simulator.analyze_embodiment_principles(organism, capability)
    console.print(Panel(Markdown(result), title="Embodied Intelligence", border_style="cyan"))

def run_homeostasis_analysis():
    console.print("\n[bold cyan]⚖️ Homeostasis Analysis[/bold cyan]")
    system = Prompt.ask("Homeostatic system to analyze")
    organism = Prompt.ask("Organism (optional)", default="")
    
    optimizer = HomeostasisOptimizer()
    console.print("\n[yellow]Analyzing self-regulation...[/yellow]")
    result = optimizer.analyze_homeostatic_system(system, organism)
    console.print(Panel(Markdown(result), title="Homeostasis Analysis", border_style="magenta"))

def run_predictive_processing():
    console.print("\n[bold cyan]🔮 Predictive Processing Analysis[/bold cyan]")
    function = Prompt.ask("Brain function to analyze")
    
    engine = PredictiveProcessingEngine()
    console.print("\n[yellow]Analyzing predictive processing...[/yellow]")
    result = engine.analyze_predictive_system(function)
    console.print(Panel(Markdown(result), title="Predictive Processing", border_style="purple"))

def run_consciousness_exploration():
    console.print("\n[bold cyan]💭 Consciousness Model Exploration[/bold cyan]")
    theory = Prompt.ask("Consciousness theory to analyze (e.g., IIT, GWT, AST)")
    
    explorer = ConsciousnessModelExplorer()
    console.print("\n[yellow]Exploring consciousness model...[/yellow]")
    result = explorer.analyze_consciousness_theory(theory)
    console.print(Panel(Markdown(result), title="Consciousness Analysis", border_style="red"))

def run_memory_analysis():
    console.print("\n[bold cyan]💾 Memory Consolidation Analysis[/bold cyan]")
    memory_type = Prompt.ask("Memory type (episodic, semantic, procedural, working)")
    species = Prompt.ask("Species", default="human")
    
    system = MemoryConsolidationSystem()
    console.print("\n[yellow]Analyzing memory system...[/yellow]")
    result = system.analyze_memory_system(memory_type, species)
    console.print(Panel(Markdown(result), title="Memory Analysis", border_style="orange1"))

def run_attention_design():
    console.print("\n[bold cyan]👁️ Attention Mechanism Design[/bold cyan]")
    attention_type = Prompt.ask("Attention type (selective, divided, executive)")
    
    designer = AttentionMechanismDesigner()
    console.print("\n[yellow]Analyzing attention mechanisms...[/yellow]")
    result = designer.analyze_attention_system(attention_type)
    console.print(Panel(Markdown(result), title="Attention Analysis", border_style="white"))

def run_integration():
    console.print("\n[bold cyan]🔗 Principle Integration[/bold cyan]")
    principles = Prompt.ask("Principles to integrate (comma-separated)")
    goal = Prompt.ask("Design goal (optional)", default="")
    
    synthesizer = IntegrationSynthesizer()
    console.print("\n[yellow]Synthesizing principles...[/yellow]")
    result = synthesizer.synthesize_principles(principles, goal)
    console.print(Panel(Markdown(result), title="Integration Synthesis", border_style="bold green"))

def run_full_analysis():
    console.print("\n[bold cyan]🔬 Full Biomimetic Research Analysis[/bold cyan]")
    focus = Prompt.ask("Research focus area")
    
    console.print("\n[yellow]Running comprehensive analysis...[/yellow]\n")
    
    results = []
    
    console.print("[cyan]Step 1/5: Neural Pattern Analysis...[/cyan]")
    analyzer = NeuralPatternAnalyzer()
    results.append(("Neural Patterns", analyzer.extract_computational_principles(focus)))
    
    console.print("[cyan]Step 2/5: Evolutionary Analysis...[/cyan]")
    engine = EvolutionaryCognitionEngine()
    results.append(("Evolution", engine.analyze_cognitive_evolution(focus)))
    
    console.print("[cyan]Step 3/5: Predictive Processing...[/cyan]")
    pp_engine = PredictiveProcessingEngine()
    results.append(("Predictive", pp_engine.analyze_predictive_system(focus)))
    
    console.print("[cyan]Step 4/5: Memory Systems...[/cyan]")
    memory = MemoryConsolidationSystem()
    results.append(("Memory", memory.analyze_memory_system(focus)))
    
    console.print("[cyan]Step 5/5: Synthesis...[/cyan]")
    synthesizer = IntegrationSynthesizer()
    combined = ", ".join([r[0] for r in results])
    results.append(("Synthesis", synthesizer.synthesize_principles(combined, f"Superintelligence for {focus}")))
    
    report = f"# Biomimetic Superintelligence Research Report\n## Focus: {focus}\n\n"
    report += "\n\n".join([f"## {title}\n{content}" for title, content in results])
    
    console.print(Panel(Markdown(report[:4000] + "..."), title="Research Report", border_style="bold green"))
    
    if Confirm.ask("Save full report?"):
        filename = f"biomimetic_research_{focus.replace(' ', '_')[:20]}.md"
        with open(filename, 'w') as f:
            f.write(report)
        console.print(f"[green]Report saved to {filename}[/green]")

def main():
    display_banner()
    
    try:
        analyzer = NeuralPatternAnalyzer()
        console.print("[green]✓ Connected to Llama model[/green]\n")
    except Exception as e:
        console.print(f"[red]Error connecting to Ollama: {e}[/red]")
        console.print("[yellow]Make sure Ollama is running with: ollama serve[/yellow]")
        sys.exit(1)
    
    while True:
        display_menu()
        choice = Prompt.ask("\nSelect option", choices=["0","1","2","3","4","5","6","7","8","9","10","11"])
        
        try:
            if choice == "0":
                console.print("[yellow]Advancing superintelligence research! Goodbye.[/yellow]")
                break
            elif choice == "1":
                run_neural_analysis()
            elif choice == "2":
                run_swarm_modeling()
            elif choice == "3":
                run_evolutionary_analysis()
            elif choice == "4":
                run_embodied_simulation()
            elif choice == "5":
                run_homeostasis_analysis()
            elif choice == "6":
                run_predictive_processing()
            elif choice == "7":
                run_consciousness_exploration()
            elif choice == "8":
                run_memory_analysis()
            elif choice == "9":
                run_attention_design()
            elif choice == "10":
                run_integration()
            elif choice == "11":
                run_full_analysis()
        except KeyboardInterrupt:
            console.print("\n[yellow]Operation cancelled[/yellow]")
        except Exception as e:
            console.print(f"[red]Error: {e}[/red]")
        
        console.print()

if __name__ == "__main__":
    main()
