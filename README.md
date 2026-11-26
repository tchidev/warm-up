# Python Pydantic v2 Nested JSON Validator

Command-line data validation utility built to enforce hierarchical schemas and type coercion on complex, nested JSON user records using Pydantic v2.

## Tech Stack
* **Python 3.9+** (native type annotations)
* **Pydantic v2** (nested `BaseModel` composition, automatic `date`/`datetime` parsing, and strict validation)

## Data Architecture (`schemas.py`)
The root `Usuario` model validates complex payloads composed of five nested schemas:
* **`DadosPessoais`:** Full name, CPF, birth date (`date`), gender, and marital status.
* **`Contato`:** Email, mobile phone, and contact preference.
* **`Endereco`:** Street address details and typed geolocation coordinates (`dict[str, float]`).
* **`Profissional`:** Role, company, salary (`float`), currency, and typed skill list (`list[str]`).
* **`Pedido`:** Order history items (`list[Pedido]`) with ID, timestamp (`datetime`), total amount, and status.

## Features
* **Hierarchical Schema Validation:** Instantiates and validates nested `Usuario` objects from `dados.json`.
* **Resilient Error Handling:** Catches `ValidationError` per record, logging the failing record `id` while continuing execution for valid entries.

## Project Structure
* `main.py` — JSON ingestion (`get_dados`), error-tolerant validation loop, and health check
* `schemas.py` — Nested Pydantic v2 data models (`Usuario` and sub-models)
* `dados.json` — Sample nested JSON dataset
* `requirements.txt` — Project dependencies

## How to Run
```bash
# 1. Clone the repository
git clone [https://github.com/tchidev/warm-up.git](https://github.com/tchidev/warm-up.git)
cd warm-up

# 2. Create and activate a virtual environment
python -m venv .venv
.venv\Scripts\activate  # Windows

# 3. Install dependencies and run
pip install -r requirements.txt
python main.py
```