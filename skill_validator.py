import re
import sys
from pathlib import Path
from dataclasses import dataclass, field


@dataclass
class ValidationResult:
    """Result of validating a single SKILL.md file."""
    path: str
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    info: list[str] = field(default_factory=list)
    score: int = 100


def parse_frontmatter(content: str) -> tuple[dict, str]:
    """Extract YAML frontmatter and body from SKILL.md content."""
    match = re.match(r'^---\s*\n(.*?)\n---\s*\n(.*)', content, re.DOTALL)
    if not match:
        return {}, content

    frontmatter_text = match.group(1)
    body = match.group(2)

    # Simple YAML parsing (key: value)
    frontmatter = {}
    current_key = None
    current_value = []

    for line in frontmatter_text.split('\n'):
        # Multi-line value continuation
        if current_key and (line.startswith('  ') or line.startswith('\t')):
            current_value.append(line.strip())
            continue
        elif current_key:
            frontmatter[current_key] = ' '.join(current_value)
            current_key = None
            current_value = []

        key_match = re.match(r'^(\w[\w-]*):\s*(.*)', line)
        if key_match:
            key = key_match.group(1)
            value = key_match.group(2).strip()
            if value == '>' or value == '|':
                current_key = key
                current_value = []
            else:
                frontmatter[key] = value

    if current_key:
        frontmatter[current_key] = ' '.join(current_value)

    return frontmatter, body


def validate_skill(file_path: Path) -> ValidationResult:
    """
    Validate a SKILL.md file against best practices.

    Checks:
    - Has valid frontmatter with required fields
    - Description is keyword-rich and specific
    - Body has clear workflow steps
    - Body has success criteria or checks
    - Body has stop conditions
    - File length is reasonable
    - No common anti-patterns
    """
    result = ValidationResult(path=str(file_path))

    try:
        content = file_path.read_text(encoding='utf-8')
    except Exception as e:
        result.errors.append(f"Cannot read file: {e}")
        result.score = 0
        return result

    # Check frontmatter exists
    frontmatter, body = parse_frontmatter(content)

    if not frontmatter:
        result.errors.append("Missing YAML frontmatter (--- block)")
        result.score -= 30

    # Check required fields
    if 'name' not in frontmatter:
        result.errors.append("Missing 'name' in frontmatter")
        result.score -= 15

    if 'description' not in frontmatter:
        result.errors.append("Missing 'description' in frontmatter — agent cannot find this skill")
        result.score -= 30
    else:
        desc = frontmatter['description']

        # Check description quality
        if len(desc) < 20:
            result.warnings.append(
                f"Description is very short ({len(desc)} chars). "
                "Add keywords matching how users describe this task."
            )
            result.score -= 10

        if len(desc) > 300:
            result.warnings.append(
                f"Description is very long ({len(desc)} chars). "
                "Keep it concise — the agent only needs routing keywords."
            )
            result.score -= 5

        # Check for vague descriptions
        vague_words = ['helps with', 'useful for', 'general', 'various', 'miscellaneous']
        for word in vague_words:
            if word in desc.lower():
                result.warnings.append(
                    f"Description contains vague phrase '{word}'. "
                    "Use specific trigger keywords instead."
                )
                result.score -= 5

        # Check for trigger keywords
        trigger_phrases = ['use when', 'triggers on', 'use this when', 'activate when']
        has_trigger = any(p in desc.lower() for p in trigger_phrases)
        if not has_trigger:
            result.warnings.append(
                "Description doesn't explicitly state when to trigger. "
                "Add 'Use when...' or 'Triggers on:' for better routing."
            )
            result.score -= 5

    # Check body quality
    lines = body.strip().split('\n')
    non_empty_lines = [l for l in lines if l.strip()]

    if len(non_empty_lines) < 5:
        result.warnings.append(
            f"Body is very short ({len(non_empty_lines)} lines). "
            "Add workflow steps, checks, and stop conditions."
        )
        result.score -= 10

    if len(non_empty_lines) > 200:
        result.warnings.append(
            f"Body is very long ({len(non_empty_lines)} lines). "
            "Consider splitting into SKILL.md + supporting files."
        )
        result.score -= 5

    # Check for workflow structure
    has_numbered_steps = any(re.match(r'^\d+\.', l.strip()) for l in lines)
    has_headers = any(l.strip().startswith('#') for l in lines)

    if not has_numbered_steps and not has_headers:
        result.warnings.append(
            "No numbered steps or headers found. "
            "Skills work best as structured procedures."
        )
        result.score -= 10

    # Check for success criteria
    body_lower = body.lower()
    success_keywords = ['success criteria', 'done when', 'verify', 'check', 'confirm', 'validate']
    has_success = any(kw in body_lower for kw in success_keywords)
    if not has_success:
        result.warnings.append(
            "No success criteria found. Add a section defining 'done'."
        )
        result.score -= 5

    # Check for stop conditions
    stop_keywords = ['stop', 'pause', 'ask the user', 'do not proceed', 'halt', 'abort']
    has_stop = any(kw in body_lower for kw in stop_keywords)
    if not has_stop:
        result.warnings.append(
            "No stop conditions found. Define when the agent should "
            "pause and ask for human input."
        )
        result.score -= 5

    # Check for anti-patterns
    if 'always' in body_lower and body_lower.count('always') > 3:
        result.info.append(
            "Many 'always' directives found. If these apply to every task, "
            "consider moving them to CLAUDE.md instead."
        )

    # Check for dangerous operations without safety
    dangerous = ['rm -rf', 'drop table', 'delete from', 'force push', '--force']
    for d in dangerous:
        if d in body_lower and 'disable-model-invocation' not in str(frontmatter):
            result.warnings.append(
                f"Contains dangerous operation '{d}' but "
                "disable-model-invocation is not set to true."
            )
            result.score -= 10

    # Bonus points
    if 'context: fork' in content:
        result.info.append("Using subagent isolation (context: fork) — good practice")

    if 'allowed-tools' in str(frontmatter):
        result.info.append("Tool restrictions in place — good security practice")

    result.score = max(0, min(100, result.score))
    return result


def validate_skills_directory(skills_dir: str) -> list[ValidationResult]:
    """Validate all SKILL.md files in a directory tree."""
    skills_path = Path(skills_dir)
    results = []

    for skill_file in skills_path.rglob("SKILL.md"):
        results.append(validate_skill(skill_file))

    return results


def print_report(results: list[ValidationResult]) -> None:
    """Print a formatted validation report."""
    print("=" * 60)
    print("  SKILL.md VALIDATION REPORT")
    print("=" * 60)

    if not results:
        print("\n  No SKILL.md files found.")
        return

    total_score = 0
    for result in results:
        total_score += result.score
        grade = "A" if result.score >= 90 else "B" if result.score >= 75 else "C" if result.score >= 60 else "F"

        print(f"\n  [{grade}] {result.path} (score: {result.score}/100)")

        for error in result.errors:
            print(f"    {error}")
        for warning in result.warnings:
            print(f"    {warning}")
        for info in result.info:
            print(f"    {info}")

    avg = total_score / len(results) if results else 0
    print(f"\n{'=' * 60}")
    print(f"  Skills validated: {len(results)}")
    print(f"  Average score: {avg:.0f}/100")
    print("=" * 60)


if __name__ == "__main__":
    search_paths = sys.argv[1:] if len(sys.argv) > 1 else [
        ".claude/skills",
        ".windsurf/skills",
        ".cursor/skills",
    ]

    all_results = []
    for path in search_paths:
        if Path(path).exists():
            print(f"Scanning: {path}")
            all_results.extend(validate_skills_directory(path))

    if not all_results:
        print("No SKILL.md files found in default locations.")
        print("Usage: python skill_validator.py <path-to-skills-dir>")
    else:
        print_report(all_results)
