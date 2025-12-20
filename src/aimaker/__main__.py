"""
Точка входа для запуска AIMaker как модуля.

Этот файл позволяет запускать CLI командой:
    python -m aimaker

Или после установки:
    aimaker
"""

from .cli import cli

def main():
    cli()

if __name__ == "__main__":
    main()
