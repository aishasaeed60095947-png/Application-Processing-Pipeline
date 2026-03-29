# Application Processing Pipeline

A simple Python-based application processing pipeline demonstrating the use of Data Structures (Queue and Stack).

## Overview

This project simulates a startup application processing workflow:
1. **Ingestion**: Messy startup names are cleaned (lowercase, stripped) and added to an **Application Inbox**.
2. **Processing (FIFO)**: Applications are processed in the order they were received using a **Queue** (`collections.deque`).
3. **Undo/History (LIFO)**: A history of processed applications is kept in a **Stack**, allowing for "undo" or reversion of the last action.

## Key Features

- **Queue (First-In-First-Out)**: Uses `deque.popleft()` for efficient processing.
- **Stack (Last-In-First-Out)**: Uses standard list `pop()` for reversion history.
- **Data Cleaning**: Demonstrates basic string manipulation in Python.

## Installation

No external dependencies are required. The project uses Python's built-in `collections` module.

## Usage

Simply run the script using Python:

```bash
python pipeline.py
```

## Example Output

```text
Ingesting messy data: [' TechCorp ', 'bio-gen', '  AI-Solutions  ', 'Fin-Tech ']

Processing Applications (FIFO):
Approving: techcorp
Approving: bio-gen
Approving: ai-solutions
Approving: fin-tech

Simulating error... Reverting last action (LIFO):
Reverting approval for: fin-tech
```

## License

MIT
