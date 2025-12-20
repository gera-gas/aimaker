"""
Основной CLI модуль AIMaker.

Здесь только объявления групп команд.
Вся логика вынесена в модули commands/.
"""

import click
from .commands import config  # Импортируем модуль с командами

@click.group()
def cli():
    """AIMaker: AI model factory for training, optimization, and deployment."""
    pass

# Регистрируем группу команд config
cli.add_command(config.config_group)
# Позже добавим:
# cli.add_command(info.info_command)
# cli.add_command(check.check_command)

# Экспортируем cli для __main__.py
__all__ = ["cli"]
