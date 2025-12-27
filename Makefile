.PHONY: install dev test clean

install:
	uv pip install -e .

dev: install
	uv pip install -e .[dev]

test:
	pytest tests/ -v

clean:
	rm -rf .pytest_cache .mypy_cache .coverage
	find . -name "__pycache__" -exec rm -rf {} +
	find . -name "*.pyc" -delete

reinstall: clean install
