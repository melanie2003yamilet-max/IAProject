# OOP Version (v2)

## Local Execution

To run locally:

    cd v2_oop
    python3 bank_app.py

## Docker Execution

To build and run in Docker:

    cd v2_oop
    docker build -t bank-app-oop .
    docker run -it --rm bank-app-oop

## OOP Design

- **Class**: `Account`
- **Encapsulated attributes**: `_balance`, `_transactions`
- **Methods**: `deposit()`, `withdraw()`, `get_balance()`, `get_transactions()`
- **Error handling**: raises `ValueError` for invalid operations (non-positive amounts, overdraft)
- **No global state** used
