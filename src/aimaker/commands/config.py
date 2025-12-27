"""
Команды для управления конфигурацией AIMaker.

Реализует группу команд 'config' с подкомандами:
    init    - инициализация конфига
    show    - показ текущего конфига
    set     - установка значения (будет позже)
    get     - получение значения (будет позже)
"""

import click
from pathlib import Path
from ..utils import output, config

# Создаём группу команд config
@click.group()
def config_group():
    """AIMaker configuration management."""
    pass

# Подкоманда: config init
@config_group.command()
@click.option(
    "--force", "-f",
    is_flag=True,
    help="Overwrite existing configuration"
)
def init(force: bool):
    """
    Initializes the configuration file for AIMaker.
    
    Creates a standard config in в ~/.aimaker/config.yaml
    with default settings.
    """
    # Проверяем, существует ли уже конфиг
    if config.config_exists() and not force:
        output.print_warning(f"The configuration already exists: {config.get_config_path()}")
        output.print_info("Use --force to overwrite.")
        return
    
    # Получаем конфиг по умолчанию
    default_config = config.get_default_config()
    
    # Сохраняем
    if config.save_config(default_config):
        output.print_success(f"Configuration created: {config.get_config_path()}")
        
        # Показываем содержимое
        output.print_yaml(default_config, "Config contents")
        
        # Даём подсказки
        output.console.print("\n[bold cyan]Further actions:[/bold cyan]")
        output.console.print("1. Install the Hugging Face token: [code]aimaker config set apis.huggingface_token YOUR_TOKEN[/code]")
        output.console.print("2. Set up paths: [code]aimaker config set paths.models_dir /my/models[/code]")
        output.console.print("3. Check the config: [code]aimaker config show[/code]")
    else:
        output.print_error("Failed to create configuration.")

# Подкоманда: config show  
@config_group.command()
def show():
    """
    Show current AIMaker configuration.
    """
    # Проверяем существование конфига перед загрузкой
    if not config.config_exists():
        output.print_warning("Configuration file not found.")
        output.print_info("Run first: [code]aimaker config init[/code]")
        return  # Ранний выход если конфига нет
    
    # Загружаем конфигурацию из файла
    # config.load_config() возвращает None если возникла ошибка
    loaded_config = config.load_config()
    
    if loaded_config:
        # Показываем конфиг в формате YAML с подсветкой синтаксиса
        output.print_yaml(loaded_config, f"AIMaker Configuration ({config.get_config_path()})")
    else:
        output.print_error("Failed to load configuration.")

# Экспортируем группу для регистрации в cli.py
# __all__ определяет какие имена будут экспортированы при импорте с помощью *
# Это нужно для clean импорта: from .commands import *
__all__ = ["config_group"]
