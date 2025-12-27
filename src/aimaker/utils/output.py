"""
Утилиты для красивого вывода в консоль.

Использует Rich для форматирования.
Цель: единый стиль вывода во всех командах.
"""

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.syntax import Syntax
import yaml

# Глобальный console для всего проекта
console = Console()

def print_success(message: str):
    """Вывести сообщение об успехе."""
    console.print(f"[bold green] {message}[/bold green]")

def print_warning(message: str):
    """Вывести предупреждение."""
    console.print(f"[bold yellow] {message}[/bold yellow]")

def print_error(message: str):
    """Вывести сообщение об ошибке."""
    console.print(f"[bold red] {message}[/bold red]")

def print_info(message: str):
    """Вывести информационное сообщение."""
    console.print(f"[bold cyan] {message}[/bold cyan]")

def print_table(title: str, data: dict):
    """
    Вывести словарь в виде таблицы.
    
    Args:
        title: Заголовок таблицы
        data: Словарь {ключ: значение}
    """
    table = Table(title=title, show_header=True, header_style="bold magenta")
    table.add_column("Key", style="cyan", width=20)
    table.add_column("Value", style="green")
    
    for key, value in data.items():
        table.add_row(str(key), str(value))
    
    console.print(table)

def print_yaml(data: dict, title: str = "YAML данные"):
    """
    Вывести словарь в виде YAML с подсветкой синтаксиса.
    
    Args:
        data: Словарь для вывода
        title: Заголовок панели
    """
    yaml_str = yaml.dump(data, default_flow_style=False, allow_unicode=True)
    syntax = Syntax(yaml_str, "yaml", theme="monokai")
    console.print(Panel(syntax, title=title, border_style="blue"))

__all__ = [
    "console",
    "print_success",
    "print_warning", 
    "print_error",
    "print_info",
    "print_table",
    "print_yaml",
]
