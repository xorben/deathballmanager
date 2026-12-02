# Death Ball Manager

**A hands-on Software Engineering and Platform Engineering project.**

## Project Overview

Death Ball Manager is a Python-based cyberpunk sports management simulation developed as a long-term personal engineering project.

Beyond the application itself, the project aims to explore the complete software lifecycle — from application architecture and automated testing to containerization, deployment, infrastructure automation, and operational monitoring.

The simulation provides an evolving application workload for a self-hosted Kubernetes environment.

## Project Status

**Active development – Version 0.2**

The project is being developed incrementally, with a focus on maintainability, modular architecture, automated testing, and sustainable technical decisions.

The current development phase focuses on the application core and domain model. Platform integration will follow in subsequent development phases.

## Engineering Objectives

- Maintainable and modular software architecture
- Clear separation of responsibilities
- Object-oriented design and domain modeling
- Automated testing and regression prevention
- Reproducible builds and deployments
- Infrastructure and operational automation
- Continuous technical improvement

## Technology Stack

### Current

- Python
- pytest
- Git and GitHub
- Linux

### Planned

- Containerization
- Kubernetes / K3s
- CI/CD pipelines
- GitOps
- Container registry
- Monitoring and observability
- MLOps and machine learning integration

## Application Architecture

The application is organized into separate modules:

| Module | Responsibility |
| --- | --- |
| `domain/` | Domain models and business entities |
| `engine/` | Simulation and application logic |
| `config/` | Application configuration |
| `i18n/` | Internationalization |
| `test/` | Automated tests |

## Development Roadmap

### Version 0.1 – Simulation Core

**Status: Completed**

- [x] Player and team models
- [x] Match simulation
- [x] Combat and scoring mechanics
- [x] Event processing
- [x] Automated unit tests

### Version 0.2 – Management Layer

**Status: In Progress**

- Extended player development
- Team and roster management
- League and season management
- Financial and transfer systems
- Application state persistence

### Future Development – Platform Integration

**Status: Planned**

- [ ] Containerized application
- [ ] Automated build and test pipelines
- [ ] Deployment to a self-hosted K3s cluster
- [ ] GitOps-based deployment workflows
- [ ] Application monitoring and observability

### Long-Term Exploration

**Status: Planned**

- [ ] Machine learning integration
- [ ] MLOps workflows
- [ ] Data-driven simulation and decision-making

## Getting Started

### Clone the Repository

```bash
git clone https://github.com/xorben/deathballmanager.git
cd deathballmanager
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Automated Tests

```bash
python -m pytest
```

## Motivation

As a professional Software Engineer with a background in platform automation, database engineering, and Unix infrastructure, I use this project to further develop my expertise in modern software engineering and cloud-native technologies.

The project emphasizes practical implementation, continuous learning, and the integration of application development with infrastructure and operational engineering.

## Engineering Philosophy

> Maintainable code. Reliable systems. Automation. Continuous learning.
