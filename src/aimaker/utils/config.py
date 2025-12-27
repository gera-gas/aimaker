"""
Утилиты для работы с конфигурацией AIMaker.

Чтение, запись, валидация конфигурационных файлов.
"""

from pathlib import Path
import yaml
from typing import Dict, Any, Optional
from .output import print_error

# Стандартный путь к конфигурации
CONFIG_DIR = Path.home() / ".aimaker"
CONFIG_FILE = CONFIG_DIR / "config.yaml"

def get_config_path() -> Path:
    """Возвращает путь к файлу конфигурации."""
    return CONFIG_FILE

def config_exists() -> bool:
    """Проверяет, существует ли конфигурационный файл."""
    return CONFIG_FILE.exists()

def load_config() -> Optional[Dict[str, Any]]:
    """
    Загружает конфигурацию из файла.
    
    Returns:
        Словарь с конфигурацией или None, если файла нет.
    """
    if not config_exists():
        return None
    
    try:
        with open(CONFIG_FILE, "r", encoding="utf-8") as f:
            return yaml.safe_load(f)
    except (yaml.YAMLError, IOError) as e:
        print_error(f"ERROR of config read: {e}")
        return None

def save_config(config: Dict[str, Any]) -> bool:
    """
    Сохраняет конфигурацию в файл.
    
    Args:
        config: Словарь с конфигурацией
        
    Returns:
        True если успешно, False если ошибка
    """
    try:
        # Создаём директорию, если её нет
        CONFIG_DIR.mkdir(parents=True, exist_ok=True)
        
        # Сохраняем в YAML
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            yaml.dump(config, f, default_flow_style=False, allow_unicode=True)
        
        return True
    except IOError as e:
        print_error(f"ERROR of config write: {e}")
        return False

def get_default_config() -> Dict[str, Any]:
    """
    Возвращает конфигурацию по умолчанию.
    
    Returns:
        Словарь со стандартной конфигурацией
    """
    return {
        "paths": {
            "cache_dir": str(CONFIG_DIR / "cache"),
            "models_dir": str(CONFIG_DIR / "models"),
            "datasets_dir": str(CONFIG_DIR / "datasets"),
        },
        "defaults": {
            "model_format": "onnx",
            "quantization": "int8", 
            "target_device": "cpu",
        },
        "apis": {
            "huggingface_token": "",
            "openai_key": "",
        },
        "features": {
            "auto_update_check": True,
            "telemetry": False,
            "color_output": True,
        }
    }

__all__ = [
    "get_config_path",
    "config_exists", 
    "load_config",
    "save_config",
    "get_default_config",
]
