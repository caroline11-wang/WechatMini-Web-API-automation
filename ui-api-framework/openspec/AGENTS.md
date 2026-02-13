# OpenSpec Instructions

Instructions for AI coding assistants using OpenSpec for spec-driven development.

## TL;DR Quick Checklist

- Search existing work: `openspec spec list --long`, `openspec list`
- Decide scope: new capability vs modify existing capability
- Pick a unique `change-id`: kebab-case, verb-led (`add-`, `update-`, `remove-`, `refactor-`)
- Scaffold: `proposal.md`, `tasks.md`, optional `design.md`, and delta specs per affected capability
- Write deltas: use `## ADDED|MODIFIED|REMOVED|RENAMED Requirements`; include at least one `#### Scenario:` per requirement
- Validate: `openspec validate [change-id] --strict` and fix issues
- Request approval: Do not start implementation until proposal is approved

## Three-Stage Workflow

### Stage 1: Creating Changes
Create proposal when you need to:
- Add features or functionality
- Make breaking changes (API, schema)
- Change architecture or patterns
- Optimize performance (changes behavior)
- Update security patterns

Skip proposal for:
- Bug fixes (restore intended behavior)
- Typos, formatting, comments
- Dependency updates (non-breaking)
- Configuration changes
- Tests for existing behavior

### Stage 2: Implementing Changes
1. Read `proposal.md`
2. Read `design.md` (if exists)
3. Read `tasks.md`
4. Implement tasks sequentially
5. Mark tasks complete only when verified

### Stage 3: Archiving Changes
- Move `changes/[name]/` → `changes/archive/YYYY-MM-DD-[name]/`
- Update `specs/` if capability changed
- Run `openspec validate --strict`

## Directory Structure

```
openspec/
├── project.md
├── specs/
│   └── [capability]/
│       └── spec.md
├── changes/
│   ├── [change-name]/
│   │   ├── proposal.md
│   │   ├── tasks.md
│   │   └── specs/
│   │       └── [capability]/
│   │           └── spec.md
│   └── archive/
```

## Spec Format Rules

- Requirements MUST use SHALL/MUST language.
- Each requirement MUST have at least one `#### Scenario:`.
- Use `## ADDED|MODIFIED|REMOVED|RENAMED Requirements` in change specs.
