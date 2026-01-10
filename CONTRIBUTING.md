# Contributing Guidelines

## Code Style

We follow PEP 8 with these tools:
- **black** for code formatting
- **ruff** for linting
- **mypy** for type checking

## Pull Request Process

1. Create a feature branch: `git checkout -b feature/your-feature-name`
2. Make your changes and run tests
3. Format code: `black src tests`
4. Lint code: `ruff check src tests --fix`
5. Run tests: `pytest --cov=src`
6. Push to GitHub and create PR

## Testing Requirements

- All new features must include tests
- Maintain >80% code coverage
- Run `pytest` before committing

## Commit Message Format

```
<type>: <subject>

<body>

<footer>
```

Types: feat, fix, docs, style, refactor, test, chore

Example:
```
feat: add diabetes risk prediction endpoint

- Implement Random Forest model integration
- Add patient data validation
- Include prediction confidence scoring

Closes #123
```

## Pre-commit Hooks

Run before every commit:
```bash
pre-commit run --all-files
```

## Documentation

- Document new endpoints in docstrings
- Update README for new features
- Add type hints to all functions
- Include usage examples

## Issue Guidelines

- Use issue templates
- Provide reproducible examples
- Include environment details
