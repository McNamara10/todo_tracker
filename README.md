# TODO Tracker

CLI application for task management with CSV file persistence.

## Status

🚧 **Work in Progress** - MVP Development

## Project Structure

```
todo-tracker/
├── src/
│   ├── models/      # Data models
│   ├── utils/       # Validation utilities
│   ├── storage/     # CSV storage layer
│   ├── services/    # Business logic
│   └── cli/         # Command-line interface
├── tests            # Test suite
```

## Architecture

Clean Architecture with 5 layers:
- **Models** - Data structures
- **Utils** - Validation functions
- **Storage** - CSV persistence
- **Services** - Business logic
- **CLI** - User interface

## Development

```bash
# Setup virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install pytest

# Run tests
pytest
```

## Requirements

- Python 3.7+
- No external dependencies (uses standard library only)

---

**Author:** Marcello Orrù
**License:** MIT
