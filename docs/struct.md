```text
aimaker/
├── src/
│   └── aimaker/
│       ├── __init__.py
│       ├── __main__.py      # Точка входа: python -m aimaker
│       ├── cli.py           # Только группы команд и декораторы
│       │
│       ├── commands/        # Все реализации команд
│       │   ├── __init__.py
│       │   ├── info.py      # Команда info
│       │   ├── config.py    # Группа config и её подкоманды
│       │   └── check.py     # Команда check
│       │
│       ├── core/            # Ядро (будущие компоненты)
│       │   └── inspector.py
│       │
│       └── utils/           # Вспомогательные утилиты
│           ├── __init__.py
│           ├── output.py    # Работа с Rich для вывода
│           ├── config.py    # Чтение/запись конфига
│           └── dependencies.py # Проверка зависимостей
```
