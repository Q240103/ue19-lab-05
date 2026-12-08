# ue19-lab-05

Petite application Python 3 qui utilise la librairie [requests](https://docs.python-requests.org/en/latest/)
pour interroger l'API publique [Official Joke API](https://official-joke-api.appspot.com/random_joke)
et afficher une blague aléatoire dans le terminal.

Projet réalisé dans le cadre du laboratoire 5 (Git, CI/CD, conteneurs) du cours de gestion de la sécurité opérationnelle.

## Fonctionnalités

- Appel HTTP GET vers l'API (avec un timeout de 10 secondes).
- Affichage de la question (`setup`) puis de la chute (`punchline`).
- Gestion des erreurs réseau : message sur `stderr` et code de sortie 1.

## Prérequis

- Python 3.9 ou plus récent, ou Docker.

## Installation et lancement en local

```bash
git clone https://github.com/<votre-compte>/ue19-lab-05.git
cd ue19-lab-05
python -m venv .venv
source .venv/bin/activate      # Windows : .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

## Lancement avec Docker

```bash
docker build -t ue19-lab-05 .
docker run --rm ue19-lab-05
```

## Exemple de sortie

```
What do you call a bear with no teeth?
A gummy bear.
```

## Structure du dépôt

| Fichier            | Rôle                                      |
|--------------------|-------------------------------------------|
| `app.py`           | Programme qui interroge l'API             |
| `requirements.txt` | Dépendances Python                        |
| `Dockerfile`       | Construction de l'image du conteneur      |
| `README.md`        | Documentation                             |
