# Contributing to EcomBI

Thank you for your interest in contributing to the **EcomBI** project! This document provides guidelines and instructions for team members and external contributors.

---

## 📋 Table of Contents

- [Getting Started](#getting-started)
- [Development Workflow](#development-workflow)
- [Code Standards](#code-standards)
- [Commit Message Guidelines](#commit-message-guidelines)
- [Pull Request Process](#pull-request-process)
- [Testing](#testing)
- [Reporting Issues](#reporting-issues)

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone git@github.com:sophatvitou/EcomBI.git
cd EcomBI/data-eng-project
```

### 2. Set Up Your Environment

```bash
# Copy environment template
cp .env.example .env

# Edit .env with your local configuration (or ask team lead for values)
# Important: Never commit .env file
```

### 3. Install Docker

Ensure [Docker Desktop](https://www.docker.com/products/docker-desktop) is installed and running.

### 4. Start the Project

```bash
docker-compose up -d
```

### 5. Verify Setup

```bash
docker-compose ps  # All services should show "healthy" or "Up"
```

---

## 📝 Development Workflow

### Creating a Feature Branch

1. **Update main branch**
   ```bash
   git checkout main
   git pull origin main
   ```

2. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

   **Branch naming conventions:**
   - `feature/` - New features
   - `bugfix/` - Bug fixes
   - `docs/` - Documentation updates
   - `refactor/` - Code refactoring
   - `test/` - Test additions
   - `chore/` - Maintenance tasks

3. **Make your changes**
   - Create small, focused commits
   - Test your changes locally
   - Follow code standards (see below)

4. **Push your branch**
   ```bash
   git push origin feature/your-feature-name
   ```

---

## 💻 Code Standards

### Python Code Style

Follow **PEP 8** standards:

```bash
# Check code style
pip install flake8
flake8 dags/ api/ dashboard/ ml_pipeline/

# Auto-format code
pip install black
black dags/ api/ dashboard/ ml_pipeline/
```

### Project Structure

#### Adding a New Data Source

```
dags/
├── fetch_[source_name].py        # Extraction logic
└── [source_name]_transform.py    # Related transformation

ecommerce_dbt/models/
├── staging/
│   └── stg_[source_name].sql     # Raw data cleaning
├── marts/
│   └── fct_[source_name].sql     # Business logic
└── ml_features/
    └── ml_[source_name].sql      # ML feature engineering
```

#### Adding a Dashboard Page

```
dashboard/pages/
├── 01_products.py
├── 02_sales.py
├── NN_feature_name.py            # New pages: increment NN
└── views/
    └── feature_name.py           # Helper functions
```

### Documentation

- Add docstrings to all functions and classes
- Use clear, descriptive variable names
- Document complex logic with inline comments

```python
def extract_user_data(api_url: str) -> pd.DataFrame:
    """
    Fetch user data from the DummyJSON API.
    
    Args:
        api_url (str): Base URL of the API endpoint
        
    Returns:
        pd.DataFrame: User data with columns [id, username, email, ...]
        
    Raises:
        requests.RequestException: If API call fails
    """
    pass
```

---

## 📌 Commit Message Guidelines

Write clear, descriptive commit messages:

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Example Commits

```
feat(dags): add customer segmentation pipeline
- Extracts customer purchase patterns
- Implements RFM scoring model
- Closes #42

fix(dashboard): resolve performance issue in sales page
- Optimize database queries
- Add query caching

docs(README): update setup instructions

refactor(api): simplify database connection logic

test(dags): add unit tests for data validation
```

---

## 🔄 Pull Request Process

### Before Creating a PR

1. **Run tests locally**
   ```bash
   # For dbt models
   docker exec ecommerce_dbt dbt test
   
   # For Python code
   pytest dags/ api/ dashboard/
   ```

2. **Update documentation**
   - Update README.md if adding features
   - Update CHANGELOG.md
   - Add inline code comments

3. **Check for secrets**
   ```bash
   # Verify no .env or credentials in commit
   git diff --cached
   ```

### Creating a Pull Request

1. **Push your branch**
   ```bash
   git push origin feature/your-feature-name
   ```

2. **Open PR on GitHub**
   - Title: Clear, descriptive title
   - Description: Include what/why/how
   - Link related issues: `Closes #123`
   - Screenshots for UI changes

3. **PR Template**
   ```markdown
   ## Description
   Brief description of changes
   
   ## Type of Change
   - [ ] New feature
   - [ ] Bug fix
   - [ ] Documentation update
   
   ## Testing
   - [ ] Tested locally
   - [ ] All tests pass
   
   ## Screenshots (if applicable)
   Add screenshots for UI changes
   
   ## Checklist
   - [ ] Code follows style guidelines
   - [ ] No new warnings generated
   - [ ] Tests added/updated
   - [ ] Documentation updated
   - [ ] No secrets/credentials committed
   ```

### PR Review & Approval

- At least **one team member review** required
- Address all comments before merging
- Squash commits for cleaner history (optional)

---

## 🧪 Testing

### Running Tests

```bash
# dbt model tests
docker exec ecommerce_dbt dbt test --select staging

# Python unit tests
docker exec airflow-scheduler pytest /dags/tests/

# Integration tests
docker-compose exec airflow-scheduler python -m pytest
```

### Adding Tests

```python
# dags/tests/test_fetch_users.py
import unittest
from dags.fetch_users import extract_user_data

class TestUserExtraction(unittest.TestCase):
    def test_extract_returns_dataframe(self):
        result = extract_user_data("https://api.example.com")
        self.assertIsNotNone(result)
        self.assertEqual(len(result.columns), 5)
```

---

## 🐛 Reporting Issues

### Creating an Issue

Use the GitHub issue tracker with proper formatting:

```markdown
## Description
Clear description of the issue

## Steps to Reproduce
1. Step 1
2. Step 2
3. Expected result vs Actual result

## Environment
- Docker version: 
- OS: 
- Branch: 

## Logs
Attach relevant logs
```

### Issue Labels

- `bug` - Bug reports
- `enhancement` - Feature requests
- `documentation` - Documentation improvements
- `good first issue` - Good for beginners
- `help wanted` - Need community input

---

## 👥 Team Members & Roles

### Adding Team Members to the Repository

**Via GitHub:**

1. Go to **Settings → Collaborators**
2. Click **Add people**
3. Enter username and select permission level:
   - **Maintain**: Can push, merge, manage team
   - **Develop**: Can push and create PRs
   - **Triage**: Can manage issues and PRs (read-only code)
   - **Read**: View-only access

### Recommended Setup

```
Project Lead: admin123
├── Lead Dev: Maintain
├── Data Engineer: Develop
└── Full Stack Dev: Develop
```

---

## 📚 Resources

- [dbt Documentation](https://docs.getdbt.com/)
- [Apache Airflow Docs](https://airflow.apache.org/docs/)
- [FastAPI Guide](https://fastapi.tiangolo.com/)
- [Streamlit Docs](https://docs.streamlit.io/)
- [Docker Best Practices](https://docs.docker.com/develop/dev-best-practices/)

---

## ❓ Questions?

- 💬 Create a GitHub Discussion
- 📧 Contact the project lead
- 🐛 Create an issue for blockers

---

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

**Happy Contributing! 🚀**
