# Skills vs Tools for AI Coding Agents

Code examples from the blog post: [Skills vs Tools for AI Coding Agents: The SKILL.md Pattern and When to Use Each](https://www.onemancrew.dev/blog/skills-vs-tools-ai-coding-agents)

## 📁 Files

| File / Directory | Description |
|------------------|-------------|
| `skill_validator.py` | Validates SKILL.md files against best practices — checks frontmatter, descriptions, workflow structure, stop conditions, and anti-patterns |
| `examples/deploy/` | Production deployment skill with pre-deploy checks, build, and recovery |
| `examples/code-review/` | Code review skill with security, performance, and test coverage audit |
| `examples/security-audit/` | Security audit checklist skill with subagent isolation |
| `examples/database-migration/` | Database migration workflow with hard rules and naming conventions |
| `examples/setup-env/` | Developer onboarding skill with bundled environment check script |

## 📦 Installation

No external dependencies — the validator uses Python standard library only.

```bash
git clone https://github.com/OneManCrew/skills-vs-tools-ai-agents.git
cd skills-vs-tools-ai-agents

# Python 3.10+ required
python --version
```

## 🚀 Usage

### Validate your SKILL.md files

```bash
# Scan default skill directories (.claude/skills, .windsurf/skills, .cursor/skills)
python skill_validator.py

# Scan a specific directory
python skill_validator.py /path/to/your/skills

# Validate the included examples
python skill_validator.py examples
```

### Use the example skills

Copy any example skill folder into your project's `.claude/skills/` directory:

```bash
# Copy the deploy skill to your project
cp -r examples/deploy /path/to/your/project/.claude/skills/

# Copy all examples
cp -r examples/* /path/to/your/project/.claude/skills/
```

## 🏗️ Skill Structure

```
.claude/skills/
├── my-skill/
│   ├── SKILL.md           # Required: instructions + YAML frontmatter
│   ├── reference.md        # Optional: detailed docs (loaded on demand)
│   ├── templates/           # Optional: code templates
│   └── scripts/             # Optional: executable helper scripts
```

## 📝 Blog Post

Read the full article with explanations, patterns, and the complete comparison:
[Skills vs Tools for AI Coding Agents](https://www.onemancrew.dev/blog/skills-vs-tools-ai-coding-agents)
