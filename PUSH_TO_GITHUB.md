# Push the companion repository to GitHub

The ZIP is supplied as source files; it does not contain a Git remote or your credentials. You create the GitHub repository and push it from your own computer.

## 1. Extract and open the folder

Extract `0-to-HERO_Companion_Repository.zip`, then open a terminal in the extracted `0-to-hero` folder (the folder containing this file and `pyproject.toml`).

## 2. Run the checks before publishing

```bash
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[test]"
python -m pytest -q
```

The normal suite should pass. The three folders under `part5_portfolio/additional_practice/debugging_lab/` intentionally contain failing tests until a learner fixes their bugs; they are excluded from the root test suite.

## 3. Create an empty GitHub repository

On GitHub, create a new repository named `0-to-hero` (or another name you prefer). For the simplest first push, do not initialise it with a README, licence or `.gitignore`, because those files are already in this folder.

## 4. Initialise Git and push

Replace the URL below with the HTTPS or SSH URL shown by GitHub for your new repository.

```bash
git init
git add .
git status
git commit -m "Initial 0 to HERO companion repository"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/0-to-hero.git
git push -u origin main
```

If Git asks for your identity, configure the name and email you want associated with commits:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

Use GitHub's browser sign-in, Git Credential Manager or SSH authentication. Never paste a personal access token into the repository, a README, a source file or a chat.

## 5. Check the result

Refresh your GitHub repository page and confirm that the top-level `README.md`, `pyproject.toml`, chapter folders, projects and `ADDITIONAL_PRACTICE_AND_DEBUGGING.md` are visible. Confirm that `.env` files, `.venv`, model weights and cache folders were not committed.

## Before making the repository public

The repository does not yet declare an open-source licence. Confirm that you own or have permission to publish the manuscript excerpts and all code before selecting a licence. Review `LICENSES_AND_DATA.md`. The sample data in the learning projects are synthetic. Keep the deliberately faulty debugging exercises clearly labelled as intentional teaching material.
