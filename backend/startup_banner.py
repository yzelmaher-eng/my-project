"""
Startup Banner - Clean, beautiful console output
"""

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich import box
import structlog

console = Console()


def print_startup_banner(config_info: dict):
    """
    Print a clean, beautiful startup banner
    
    Args:
        config_info: Dict with keys like:
            - version: str
            - port: int
            - rag_messages: int
            - agents_loaded: int
            - embedding_model: str
            - python_path: str
    """
    
    # Clear some space
    console.print()
    
    # ASCII Art Banner
    banner = """
    ╔═══════════════════════════════════════════════════════╗
    ║                                                       ║
    ║         ██╗ █████╗ ██████╗ ██╗   ██╗██╗███████╗      ║
    ║         ██║██╔══██╗██╔══██╗██║   ██║██║██╔════╝      ║
    ║         ██║███████║██████╔╝██║   ██║██║███████╗      ║
    ║    ██   ██║██╔══██║██╔══██╗╚██╗ ██╔╝██║╚════██║      ║
    ║    ╚█████╔╝██║  ██║██║  ██║ ╚████╔╝ ██║███████║      ║
    ║     ╚════╝ ╚═╝  ╚═╝╚═╝  ╚═╝  ╚═══╝  ╚═╝╚══════╝      ║
    ║                                                       ║
    ║              AI Assistant Backend v{version}              ║
    ╚═══════════════════════════════════════════════════════╝
    """.format(version=config_info.get('version', '2.5'))
    
    console.print(banner, style="bold cyan")
    
    # Status Table
    table = Table(show_header=False, box=box.SIMPLE, padding=(0, 2))
    table.add_column(style="bold yellow", width=20)
    table.add_column(style="white")
    
    # Add rows
    table.add_row("🚀 Status", "[bold green]ONLINE[/bold green]")
    table.add_row("📡 Server", f"http://localhost:{config_info.get('port', 8000)}")
    table.add_row("📚 API Docs", f"http://localhost:{config_info.get('port', 8000)}/docs")
    table.add_row("🤖 Agents", str(config_info.get('agents_loaded', 0)))
    table.add_row("💾 RAG Messages", str(config_info.get('rag_messages', 0)))
    table.add_row("🔍 Embed Model", config_info.get('embedding_model', 'N/A'))
    
    console.print(Panel(table, title="[bold white]System Info[/bold white]", border_style="green"))
    
    # Features
    console.print("\n[bold cyan]✨ Features:[/bold cyan]")
    features = [
        "• Async-first architecture",
        "• Structured logging",
        "• Code execution",
        "• RAG & Memory",
        "• Agent tools"
    ]
    for feature in features:
        console.print(f"  [dim]{feature}[/dim]")
    
    console.print("\n[bold green]✓[/bold green] Ready to serve requests\n")


def print_simple_startup(config_info: dict):
    """
    Print a minimal, clean startup (no ASCII art)
    """
    console.print()
    console.print("=" * 60, style="cyan")
    console.print(f"[bold cyan]JARVIS AI Backend v{config_info.get('version', '2.5')}[/bold cyan]")
    console.print("=" * 60, style="cyan")
    
    console.print(f"\n[green]✓[/green] Server running on http://localhost:{config_info.get('port', 8000)}")
    console.print(f"[green]✓[/green] API Docs: http://localhost:{config_info.get('port', 8000)}/docs")
    console.print(f"[green]✓[/green] Agents loaded: {config_info.get('agents_loaded', 0)}")
    console.print(f"[green]✓[/green] RAG messages: {config_info.get('rag_messages', 0)}")
    console.print(f"\n[bold green]Ready![/bold green] Press CTRL+C to quit\n")


def print_error(message: str):
    """Print error in clean format"""
    console.print(f"[bold red]✗[/bold red] {message}")


def print_warning(message: str):
    """Print warning in clean format"""
    console.print(f"[bold yellow]⚠[/bold yellow] {message}")


def print_success(message: str):
    """Print success message in clean format"""
    console.print(f"[bold green]✓[/bold green] {message}")


def configure_clean_logging():
    """
    Configure structlog to be less verbose
    Only show important messages
    """
    import logging
    
    # Suppress noisy loggers
    logging.getLogger("chromadb").setLevel(logging.WARNING)
    logging.getLogger("httpx").setLevel(logging.WARNING)
    logging.getLogger("httpcore").setLevel(logging.WARNING)
    logging.getLogger("uvicorn.access").setLevel(logging.WARNING)
    
    # Custom log levels for different environments
    important_events = [
        "chat_request_received",
        "chat_completed",
        "error",
        "critical"
    ]
    
    return important_events