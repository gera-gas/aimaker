"""
Точка входа для запуска AIMaker как модуля.

Этот файл позволяет запускать CLI командой:
    python -m aimaker

Или после установки:
    aimaker
"""

from .cli import cli

if __name__ == "__main__":
    cli()
