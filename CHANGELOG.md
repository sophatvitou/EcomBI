# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

### Added
- Initial project setup with Docker Compose
- Apache Airflow orchestration pipeline
- PostgreSQL data warehouse
- dbt data transformation layer
- Streamlit analytics dashboard
- FastAPI backend service
- ML recommendation pipeline

### Changed
- Improved .gitignore with comprehensive exclusions
- Enhanced README with professional documentation

### Fixed
- N/A

---

## [1.0.0] - 2026-05-18

### Added
- Complete ETL pipeline for e-commerce data
- User, product, and cart data extraction
- Data transformation with dbt
- Analytics dashboard with multiple views
- API server for data access
- Machine learning recommendations engine

### Features
- **Data Pipeline**: Automated extraction from DummyJSON API
- **Data Warehouse**: PostgreSQL with normalized schema
- **Transformations**: dbt staging, marts, and ML models
- **Dashboard**: Streamlit with 5 analytics pages
- **API**: FastAPI with comprehensive endpoints
- **ML**: Product recommendations using scikit-learn

---

## Type Convention

- **Added** - New features
- **Changed** - Changes in existing functionality
- **Deprecated** - Soon-to-be removed features
- **Removed** - Removed features
- **Fixed** - Bug fixes
- **Security** - Security fixes

---

## Versioning Strategy

- **MAJOR.MINOR.PATCH** (e.g., 1.2.3)
- **MAJOR**: Breaking changes
- **MINOR**: New features (backward compatible)
- **PATCH**: Bug fixes

---

## How to Update Changelog

When making changes, add them to the **[Unreleased]** section with appropriate type:

```markdown
### Added
- New feature description

### Fixed
- Bug fix description
```

When releasing a new version, rename [Unreleased] to [VERSION] - DATE format.

Example:
```markdown
## [1.1.0] - 2026-06-01

### Added
- ...
```

---

**Last Updated**: May 18, 2026
