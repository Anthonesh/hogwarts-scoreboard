# Hogwarts Scoreboard 🧙‍♂️

Ce projet permet à Dumbledore de compter les points des 4 écoles : **GPT-aigle**, **Geminiard**, **Copiloufle**, **Mistralor**.

## Backend

- **Python 3.10+**
- **FastAPI**
- **SQLAlchemy** (ORM)
- **SQLite** (DB)
- **Tests** : pytest + pytest-cov (>80% coverage)

## Installation

```bash
python -m venv venv
# Sur Windows
venv\Scripts\activate
# Sur Mac/Linux
source venv/bin/activate

pip install -r requirements.txt
```

## Lancement

```bash
uvicorn app.main:app --reload
```

## Tests

```bash
pytest --cov=app
```

## Endpoints principaux

- `GET /api/v1/scores` : Liste des scores
- `POST /api/v1/scores/{school_name}/add` : Ajouter des points à une maison
- `POST /api/v1/scores/{school_name}/remove` : Retirer des points à une maison

## Structure

Voir le schéma du projet dans ce README.

## Frontend

Voir projet Swift associé.