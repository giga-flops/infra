# CLAUDE.md — giga-flops/infra

This file provides guidance for AI assistants working in this repository.

## Repository Overview

This is the **infrastructure** repository for the giga-flops organization. It contains infrastructure-as-code (IaC) definitions, configuration, and tooling for provisioning and managing infrastructure resources.

## Project Structure

This is a newly initialized repository. As the codebase grows, document the directory layout here:

```
infra/
├── CLAUDE.md          # AI assistant guidance (this file)
└── ...                # Infrastructure code to be added
```

## Development Workflow

### Branch Naming

- Feature branches should follow the pattern: `claude/<description>-<id>` or `<user>/<description>`
- Always branch from the default branch unless otherwise instructed

### Commits

- Write clear, descriptive commit messages
- Keep commits focused — one logical change per commit
- Use imperative mood in commit messages (e.g., "Add VPC module", not "Added VPC module")

### Pull Requests

- Provide a summary of changes and a test plan
- Keep PRs focused on a single concern

## Conventions

### Infrastructure Code

- Prefer declarative configuration over imperative scripts
- Keep secrets out of version control — use secret managers or environment variables
- Pin dependency and provider versions for reproducibility
- Add comments for non-obvious configuration values (e.g., CIDR ranges, instance sizes)

### File Organization

- Group related resources together by service or environment
- Keep environment-specific configuration separate from shared modules
- Name files and directories descriptively

## Testing & Validation

- Validate configuration before applying (e.g., `terraform validate`, `terraform plan`)
- Review plans carefully before applying changes to shared infrastructure
- Test changes in a non-production environment first when possible

## Common Commands

Document frequently used commands here as they are established:

```bash
# Example placeholders — update as tooling is added
# terraform init
# terraform plan
# terraform apply
```

## Important Notes

- **Never commit secrets** (API keys, passwords, tokens) to this repository
- **Review destructive changes** (resource deletions, replacements) with extra care
- **Tag infrastructure changes** with the relevant ticket or issue number when applicable
