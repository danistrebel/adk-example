# Gemini CLI Project: Out of Office Agent

This project implements a helpful "Out of Office" (OOO) agent using the Gemini CLI.

The core of this project is the `ooo-agent`, which is designed to automatically handle inquiries while a user is away. It can check calendars, answer technical questions by searching documentation, and even find a suitable coworker to help with a request.

## Project Structure

- **`main.py`**: The main entry point for the application.
- **`Dockerfile`**: Allows for building a containerized version of this agent.
- **`requirements.txt`**: Lists the Python dependencies for this project.
- **`.gemini/`**: Contains configuration and custom commands for the Gemini CLI.
- **`ooo-agent/`**: Contains the source code for the OOO agent itself. See the `GEMINI.md` file in that directory for more details.

## Python Style Guide

All Python code in this project should adhere to the following style guide to ensure consistency, readability, and maintainability. This guide is based on [PEP 8](https://www.python.org/dev/peps/pep-0008/).

### 1. Naming Conventions

-   **Variables, Functions, and Methods:** Use `snake_case` (e.g., `my_variable`, `calculate_sum`).
-   **Constants:** Use `UPPER_SNAKE_CASE` (e.g., `MAX_CONNECTIONS`, `API_KEY`).
-   **Classes:** Use `PascalCase` (also known as `CapWords`) (e.g., `MyClass`, `DatabaseConnection`).
-   **Modules and Packages:** Use short, `all-lowercase` names. Underscores can be used if it improves readability (e.g., `my_module`, `db_utils`).

### 2. Code Layout

-   **Indentation:** Use 4 spaces per indentation level. Do not use tabs.
-   **Line Length:** Limit all lines to a maximum of 79 characters for code and 72 for docstrings.
-   **Blank Lines:**
    -   Use two blank lines to separate top-level function and class definitions.
    -   Use one blank line to separate method definitions inside a class.
    -   Use blank lines sparingly inside functions to show logical sections.

### 3. Imports

-   Imports should be on separate lines:
    ```python
    # Correct
    import os
    import sys

    # Wrong
    import os, sys
    ```
-   Imports should be grouped in the following order:
    1.  Standard library imports (e.g., `os`, `datetime`).
    2.  Third-party imports (e.g., `requests`, `numpy`).
    3.  Local application/library specific imports (e.g., `from . import my_module`).
-   Use absolute imports whenever possible.

### 4. Comments and Docstrings

-   **Block Comments:** Use block comments to explain a section of code. They should be indented to the same level as the code they describe.
-   **Inline Comments:** Use inline comments sparingly. They should be separated by at least two spaces from the statement and start with a `#` and a single space.
-   **Docstrings:** Write docstrings for all public modules, functions, classes, and methods. Use `"""Triple double quotes"""`. The docstring should explain what the function/class does. For functions, it should also explain the arguments, return value, and any exceptions raised.

    ```python
    def my_function(arg1: str, arg2: int) -> bool:
        """
        This is a brief summary of what the function does.

        Args:
            arg1: Description of the first argument.
            arg2: Description of the second argument.

        Returns:
            A boolean indicating success or failure.
        """
        # ... function body ...
    ```

### 5. Type Hinting

-   Use Python's type hints for all function signatures (arguments and return values) and for complex variable declarations.
-   This improves code clarity and allows for static analysis.

    ```python
    from typing import List

    def get_users(user_ids: List[int]) -> List[dict]:
        # ...
    ```