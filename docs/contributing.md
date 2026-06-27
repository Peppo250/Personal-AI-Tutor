# Contributing to Personal AI Tutor

Thank you for your interest in contributing! We welcome bug reports, feature suggestions, documentation improvements, and pull requests.

---

## 1. Code of Conduct

* Be respectful and supportive in discussions.
* Keep explanations constructive when reviewing pull requests or responding to issues.

---

## 2. Setting Up Your Workflow

1. Fork the repository and clone your fork locally.
2. Create a feature branch:
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. Set up the development environment as described in the [Developer Guide](development.md).

---

## 3. Style Guidelines

We use **Ruff** for code linting and style checks, and **pytest** for testing. 

* Before submitting a pull request, ensure your code is formatted and passes lint checks:
  ```bash
  ruff check .
  ```
* Ensure all unit and integration tests pass:
  ```bash
  python -m pytest
  ```
* Do not introduce wildcard imports (`from module import *`). Import only the specific symbols needed.
* Write clear docstrings for new modules, classes, and helper functions.

---

## 4. Commit Message Format

We recommend writing descriptive commit messages. For example:
* `feat: add structured lesson plan generation`
* `fix: prevent potential path traversal in api`
* `docs: update setup guidelines in README`

---

## 5. Submitting Pull Requests

1. Push your feature branch to your GitHub fork:
   ```bash
   git push origin feature/your-feature-name
   ```
2. Open a Pull Request from your branch to our `main` branch.
3. Describe your changes clearly in the PR description and link to any relevant issues.
4. Verify that the GitHub Actions CI checks (linting and tests) pass successfully.
