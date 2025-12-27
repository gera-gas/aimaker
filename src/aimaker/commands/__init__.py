"""
Пакет команд AIMaker.

Каждый модуль здесь должен экспортировать:
- Либо команду (click.command)
- Либо группу команд (click.group)
"""

from .config import config_group

# Экспортируем для импорта в cli.py
__all__ = ["config_group"]
