# Contributing to Zelda Video Agent

Thank you for your interest in contributing to the Zelda Video Agent project! This document provides guidelines and instructions for contributing.

## Code of Conduct

Please be respectful and considerate of others when contributing to this project. We aim to foster an inclusive and welcoming community.

## How to Contribute

### 1. Reporting Issues
- Use the GitHub Issues tracker
- Check if the issue already exists before creating a new one
- Provide detailed information:
  - Steps to reproduce
  - Expected behavior
  - Actual behavior
  - Screenshots if applicable
  - Environment details

### 2. Feature Requests
- Use the GitHub Issues tracker with the "enhancement" label
- Clearly describe the feature and its benefits
- Provide examples if possible

### 3. Pull Requests
1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Make your changes
4. Run tests: `pytest`
5. Ensure code quality: `black src/ && isort src/ && flake8 src/`
6. Commit your changes: `git commit -m 'Add amazing feature'`
7. Push to your branch: `git push origin feature/amazing-feature`
8. Open a Pull Request

## Development Setup

### Prerequisites
- Python 3.10+
- PostgreSQL 15+
- Redis 7+
- Docker (optional)

### Local Setup
```bash
# Clone the repository
git clone https://github.com/yourusername/zelda-video-agent.git
cd zelda-video-agent

# Set up development environment
./scripts/setup.sh

# Configure environment variables
cp .env.example .env
# Edit .env with your configuration
```

### Running Tests
```bash
# Run all tests
pytest

# Run specific test file
pytest tests/unit/test_schemas.py

# Run with coverage
pytest --cov=src tests/
```

## Code Style

### Python
- Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- Use [Black](https://github.com/psf/black) for code formatting
- Use [isort](https://pycqa.github.io/isort/) for import sorting
- Maximum line length: 88 characters

### Commit Messages
- Use [Conventional Commits](https://www.conventionalcommits.org/)
- Format: `<type>(<scope>): <description>`
- Types: feat, fix, docs, style, refactor, test, chore
- Example: `feat(api): add script generation endpoint`

### Documentation
- Keep documentation up to date
- Use clear and concise language
- Include examples when helpful
- Update README.md for significant changes

## Project Structure

```
zelda-video-agent/
├── src/                    # Source code
│   ├── api/               # API layer
│   ├── core/              # Business logic
│   ├── knowledge/         # Knowledge base
│   ├── models/            # Data models
│   └── utils/             # Utilities
├── tests/                 # Test files
├── docs/                  # Documentation
├── scripts/               # Utility scripts
└── data/                  # Data files (gitignored)
```

## Areas for Contribution

### High Priority
1. Implement core agent logic
2. Integrate with LLM APIs
3. Build knowledge base system
4. Add authentication and authorization

### Medium Priority
1. Create web interface
2. Add more test coverage
3. Improve documentation
4. Optimize performance

### Low Priority
1. Add more game knowledge
2. Support additional languages
3. Integrate with video platforms

## Getting Help

- Check the [documentation](docs/development/README.md)
- Search existing issues
- Ask questions in discussions

## Recognition

Contributors will be recognized in:
- GitHub contributors list
- Project documentation
- Release notes

Thank you for contributing to making the Zelda Video Agent better!

---

*Last updated: January 2026*