#!/usr/bin/env bash
# Test: adapter-layer command/contract/pack consistency
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

python3 - "$ROOT_DIR" <<'PY'
from pathlib import Path
import json
import re
import subprocess
import sys
import yaml

root = Path(sys.argv[1])
errors = []
CODE_TRUTH_FILES = ("responsibilities", "api", "events", "data-model", "common-risks", "business-rules")


def read(path):
    return path.read_text(encoding="utf-8")


def load_yaml(path):
    try:
        return yaml.safe_load(read(path)) or {}
    except Exception as exc:
        errors.append(f"YAML parse failed: {path.relative_to(root)}: {exc}")
        return {}


def path_exists(base, raw_path):
    candidate = str(raw_path).rstrip("/")
    return (base / candidate).exists() or (root / candidate).exists()


def collect_paths(obj):
    if isinstance(obj, dict):
        if isinstance(obj.get("path"), str):
            yield obj["path"]
        for value in obj.values():
            yield from collect_paths(value)
    elif isinstance(obj, list):
        for value in obj:
            yield from collect_paths(value)


def collect_manifest_paths(obj):
    if isinstance(obj, dict):
        if isinstance(obj.get("path"), str):
            yield obj["path"]
        for value in obj.values():
            yield from collect_manifest_paths(value)
    elif isinstance(obj, list):
        for value in obj:
            if isinstance(value, str):
                yield value
            else:
                yield from collect_manifest_paths(value)


def is_code_truth_write_path(raw_path):
    path_text = str(raw_path)
    if "applications/<repo>/knowledge/{responsibilities,api,events,data-model,common-risks,business-rules}.md" in path_text:
        return True
    return bool(re.search(
        r"applications/(?:<repo>|[^/]+)/knowledge/(?:responsibilities|api|events|data-model|common-risks|business-rules)\.md$",
        path_text,
    ))


def expected_code_truth_paths(repo="<repo>"):
    return {f"applications/{repo}/knowledge/{name}.md" for name in CODE_TRUTH_FILES}


# 0. Versioned and non-ignored JSON/YAML files must parse.
tracked_or_visible = subprocess.run(
    ["git", "ls-files", "--cached", "--others", "--exclude-standard", "*.json", "*.yaml", "*.yml"],
    cwd=root,
    text=True,
    capture_output=True,
    check=True,
).stdout.splitlines()
for json_path in sorted(root / rel_path for rel_path in tracked_or_visible if rel_path.endswith(".json")):
    try:
        json.loads(read(json_path))
    except Exception as exc:
        errors.append(f"JSON parse failed: {json_path.relative_to(root)}: {exc}")
for yaml_path in sorted(root / rel_path for rel_path in tracked_or_visible if rel_path.endswith((".yaml", ".yml"))):
    try:
        yaml.safe_load(read(yaml_path))
    except Exception as exc:
        errors.append(f"YAML parse failed: {yaml_path.relative_to(root)}: {exc}")


# 1. CLAUDE.md advertised commands must match commands/*.md exactly.
command_files = {path.stem for path in (root / "commands").glob("*.md")}
claude_intro = read(root / "CLAUDE.md").split("---", 1)[0]
advertised = set(re.findall(r"`/([a-z0-9-]+)`", claude_intro))
if command_files != advertised:
    errors.append(
        "CLAUDE command list mismatch: "
        f"missing_in_claude={sorted(command_files - advertised)}, "
        f"missing_files={sorted(advertised - command_files)}"
    )


# 2. SessionStart prompt must list every command shown in commands/.
hooks = json.loads(read(root / "hooks/hooks.json"))
session_prompts = [
    hook.get("prompt", "")
    for entry in hooks.get("hooks", {}).get("SessionStart", [])
    for hook in entry.get("hooks", [])
    if hook.get("type") == "prompt"
]
hook_commands = set(re.findall(r"/([a-z0-9-]+)", "\n".join(session_prompts)))
missing_from_hook = command_files - hook_commands
if missing_from_hook:
    errors.append(f"SessionStart prompt missing commands: {sorted(missing_from_hook)}")


# 3. Each command must reference an existing node contract.
for command_path in sorted((root / "commands").glob("*.md")):
    text = read(command_path)
    if not text.startswith("---\n") or "\n---\n" not in text[4:]:
        errors.append(f"{command_path.relative_to(root)} missing YAML frontmatter fence")
        frontmatter = {}
    else:
        frontmatter_text = text.split("---", 2)[1]
        try:
            frontmatter = yaml.safe_load(frontmatter_text) or {}
        except Exception as exc:
            errors.append(f"{command_path.relative_to(root)} frontmatter is invalid YAML: {exc}")
            frontmatter = {}
    for key in ("description", "argument-hint", "allowed-tools"):
        if key not in frontmatter:
            errors.append(f"{command_path.relative_to(root)} frontmatter missing {key}")
    if "allowed-tools" in frontmatter and not isinstance(frontmatter.get("allowed-tools"), list):
        errors.append(f"{command_path.relative_to(root)} allowed-tools must be a list")
    if "allowed-tools" in frontmatter and "Skill" not in frontmatter.get("allowed-tools", []):
        errors.append(f"{command_path.relative_to(root)} should include Skill in allowed-tools for skill-driven flow")

    refs = re.findall(r"`(node-contracts/[^`]+?\.ya?ml)`", text)
    if not refs:
        errors.append(f"{command_path.relative_to(root)} has no node-contract reference")
    for ref in refs:
        if not (root / ref).exists():
            errors.append(f"{command_path.relative_to(root)} references missing {ref}")


# 4. Node contracts must point to real commands and real skills.
skill_dirs = {
    "common": root / "common/skills",
    "domains/finance": root / "domains/finance/skills",
    "finance": root / "domains/finance/skills",
}
for contract_path in sorted((root / "node-contracts").glob("*/*.yaml")):
    data = load_yaml(contract_path)
    contract_id = data.get("contract", {}).get("id")
    if contract_path.parent.name == "scenario" and not data.get("phase"):
        errors.append(f"{contract_path.relative_to(root)} scenario contract missing phase")
    if contract_path.parent.name == "program" and data.get("kind") != "standalone":
        errors.append(f"{contract_path.relative_to(root)} program contract kind must be standalone")
    entry_command = data.get("entryCommand")
    if not entry_command:
        errors.append(f"{contract_path.relative_to(root)} missing entryCommand")
    elif not (root / "commands" / f"{entry_command.lstrip('/')}.md").exists():
        errors.append(f"{contract_path.relative_to(root)} entryCommand {entry_command} has no command file")

    for key in ("primarySkill", "additionalSkills"):
        items = data.get(key, [])
        if isinstance(items, dict):
            items = [items]
        for item in items or []:
            if not isinstance(item, dict):
                errors.append(f"{contract_path.relative_to(root)} {key} item is not a mapping")
                continue
            pack = item.get("pack")
            name = item.get("name")
            if not pack or not name:
                continue
            base = skill_dirs.get(pack)
            if base is None:
                errors.append(f"{contract_path.relative_to(root)} unknown skill pack {pack}:{name}")
            elif not (base / name / "SKILL.md").exists():
                errors.append(f"{contract_path.relative_to(root)} missing skill {pack}:{name}")

    knowledge_writes = (data.get("outputs") or {}).get("knowledgeWrites") or {}
    allowed_write_paths = list(collect_paths(knowledge_writes.get("allowed", [])))
    if contract_id != "program.sync-core" and any(is_code_truth_write_path(path) for path in allowed_write_paths):
        errors.append(f"{contract_path.relative_to(root)} must not allow applications code-truth writes; only /sync-core may do that")

    if contract_id == "program.sync-core":
        writes = (data.get("outputs") or {}).get("knowledgeWrites") or {}
        if writes.get("targetApps") != "all-24-applications" or writes.get("allApplicationsFrom") != "asset-index.yaml#packs[type=application]":
            errors.append("program.sync-core must target all 24 applications via asset-index.yaml")
        missing_code_truth_paths = expected_code_truth_paths() - set(allowed_write_paths)
        if missing_code_truth_paths:
            errors.append(f"program.sync-core must explicitly allow all applications code-truth writes: missing={sorted(missing_code_truth_paths)}")


# 5. Pack manifests and asset-index paths must resolve.
pack_paths = [
    root / "common/pack.yaml",
    *sorted((root / "domains").glob("*/pack.yaml")),
    *sorted((root / "applications").glob("*/pack.yaml")),
]
for pack_path in pack_paths:
    data = load_yaml(pack_path)
    if pack_path.parent.parent.name == "applications":
        for key in ("name", "role", "description", "repo", "contains"):
            if key not in data:
                errors.append(f"{pack_path.relative_to(root)} missing required application pack field {key}")
        if data.get("name") != pack_path.parent.name:
            errors.append(f"{pack_path.relative_to(root)} name must match directory {pack_path.parent.name}")
    for section in ("contains", "references"):
        for raw_path in collect_manifest_paths(data.get(section, {})):
            if "<" in raw_path and ">" in raw_path:
                continue
            if not path_exists(pack_path.parent, raw_path):
                errors.append(f"{pack_path.relative_to(root)} {section} path missing: {raw_path}")

asset = load_yaml(root / "asset-index.yaml")
for raw_path in collect_paths(asset):
    if not path_exists(root, raw_path):
        errors.append(f"asset-index path missing: {raw_path}")

pack_names = {item.get("name") for item in asset.get("packs", []) if isinstance(item, dict)}
application_names = {item.get("name") for item in asset.get("packs", []) if isinstance(item, dict) and item.get("type") == "application"}
for application_name in sorted(application_names):
    missing_files = [name for name in CODE_TRUTH_FILES if not (root / "applications" / application_name / "knowledge" / f"{name}.md").exists()]
    if missing_files:
        errors.append(f"application {application_name} missing code-truth files: {missing_files}")
for key in ("defaultSet", "coreFinanceSet", "consumerSide"):
    for name in (asset.get("applications", {}) or {}).get(key, []) or []:
        if name not in application_names:
            errors.append(f"asset-index applications.{key} references unknown application {name}")

domain_app_union = set()
for domain, names in (asset.get("domainsMap", {}) or {}).items():
    for name in names or []:
        domain_app_union.add(name)
        if name not in application_names:
            errors.append(f"asset-index domainsMap.{domain} references unknown application {name}")
if domain_app_union != application_names:
    errors.append(
        "asset-index domainsMap does not cover all applications: "
        f"missing={sorted(application_names - domain_app_union)}, extra={sorted(domain_app_union - application_names)}"
    )

source_registry = load_yaml(root / "_meta/source-registry.yaml")
code_sources = source_registry.get("code_sources") or {}
source_repos = [repo for repo in (code_sources.get("repos") or []) if isinstance(repo, dict)]
source_apps = {repo.get("app") for repo in source_repos}
if source_apps != application_names:
    errors.append(
        "source-registry code_sources does not match application packs: "
        f"missing={sorted(application_names - source_apps)}, extra={sorted(source_apps - application_names)}"
    )
if "last_status_verified" not in code_sources or "24/24" not in str(code_sources.get("status_check", "")):
    errors.append("source-registry must record the latest 24/24 codegraph status verification")
asset_app_domains = {item.get("name"): item.get("domain") for item in asset.get("packs", []) if isinstance(item, dict) and item.get("type") == "application"}
source_app_domains = {repo.get("app"): repo.get("domain") for repo in source_repos}
if source_app_domains != asset_app_domains:
    mismatched_domains = sorted(
        name for name in application_names
        if source_app_domains.get(name) != asset_app_domains.get(name)
    )
    errors.append(f"source-registry domains do not match asset-index application domains: {mismatched_domains}")
source_consumers = {repo.get("app") for repo in source_repos if repo.get("consumer") is True}
asset_consumers = set((asset.get("applications", {}) or {}).get("consumerSide", []) or [])
if source_consumers != asset_consumers:
    errors.append(
        "source-registry consumer flags do not match asset-index applications.consumerSide: "
        f"missing={sorted(asset_consumers - source_consumers)}, extra={sorted(source_consumers - asset_consumers)}"
    )

settings_path = root / ".claude/settings.json"
try:
    claude_settings = json.loads(read(settings_path))
except Exception as exc:
    errors.append(f".claude/settings.json is invalid JSON: {exc}")
    claude_settings = {}
mcp_projects = set()
for server_name, config in (claude_settings.get("mcpServers") or {}).items():
    args = config.get("args") or []
    if config.get("command") != "codegraph":
        errors.append(f"MCP server {server_name} command must be codegraph")
    if not args or args[0] != "serve" or "--mcp" not in args or "--path" not in args:
        errors.append(f"MCP server {server_name} must run codegraph serve --mcp --path <path>")
        continue
    project_path = args[args.index("--path") + 1]
    mcp_projects.add(Path(project_path).name)
if mcp_projects != application_names:
    errors.append(
        "codegraph MCP projects do not match application packs: "
        f"missing={sorted(application_names - mcp_projects)}, extra={sorted(mcp_projects - application_names)}"
    )

codegraph_server_names = {name for name in (claude_settings.get("mcpServers") or {}) if name.startswith("codegraph-")}
for command_name in ("ask", "sync-core", "harvest", "design", "draft", "distill"):
    command_path = root / "commands" / f"{command_name}.md"
    frontmatter = yaml.safe_load(read(command_path).split("---", 2)[1]) or {}
    tool_servers = {
        tool.split("__")[1]
        for tool in frontmatter.get("allowed-tools", [])
        if isinstance(tool, str) and tool.startswith("mcp__") and "__" in tool
    }
    if tool_servers != codegraph_server_names:
        errors.append(
            f"/{command_name} allowed-tools must expose all codegraph MCP servers: "
            f"missing={sorted(codegraph_server_names - tool_servers)}, extra={sorted(tool_servers - codegraph_server_names)}"
        )

knowledge_loader = read(root / "common/skills/jdbean-knowledge-loader/SKILL.md")
loader_missing = [name for name in sorted(application_names) if f"applications/{name}" not in knowledge_loader and name not in knowledge_loader]
if loader_missing:
    errors.append(f"knowledge-loader route table missing applications: {loader_missing}")

plugin_manifest = json.loads(read(root / ".claude-plugin/plugin.json"))
plugin_description = plugin_manifest.get("description", "")
if "24 应用" not in plugin_description or "四仓库" in plugin_description or "4 仓" in plugin_description:
    errors.append("plugin.json description must describe 24 applications and not stale four-repo scope")
claude_text = read(root / "CLAUDE.md")
if "MIGRATION-PLAN.md`（迁移规范单一真相源" in claude_text or "迁移规范（单一真相源）" in claude_text:
    errors.append("CLAUDE.md must not present historical MIGRATION-PLAN.md as current single source of truth")
migration_text = read(root / "docs/restructure/MIGRATION-PLAN.md")
if "历史记录，不是当前架构真相源" not in migration_text or "asset-index.yaml" not in migration_text:
    errors.append("MIGRATION-PLAN.md must be clearly marked as historical/superseded by asset-index.yaml")
for live_path in [
    root / "asset-index.yaml",
    *sorted((root / "commands").glob("*.md")),
    *sorted((root / "node-contracts").glob("*/*.yaml")),
    root / "common/pack.yaml",
    *sorted((root / "domains").glob("*/pack.yaml")),
    *sorted((root / "domains").glob("*/knowledge/*.md")),
]:
    if live_path.exists() and "MIGRATION-PLAN" in read(live_path):
        errors.append(f"live asset must not use historical MIGRATION-PLAN as rule source: {live_path.relative_to(root)}")

registry = read(root / "domains/finance/knowledge/business-rules-registry.md")
registry_missing = [name for name in sorted(application_names) if f"applications/{name}/knowledge/business-rules.md" not in registry]
if registry_missing:
    errors.append(f"business-rules-registry missing application code-truth pointers: {registry_missing}")


# 5b. Cross-reference links to domains/finance must include the sub-directory
# level (knowledge/ | skills/ | templates/). A bare `domains/finance/<x>.md`
# points at a non-existent file. Code-truth files are not hand-fixed here:
# known offenders must be recorded in _meta/gaps.md and later repaired by /sync-core.
bare_finance_link = re.compile(r"domains/finance/[a-z0-9-]+\.md")
allowed_finance_subdirs = ("knowledge/", "skills/", "templates/", "pack.yaml")
gaps_text = read(root / "_meta/gaps.md")
code_truth_file_pattern = re.compile(
    r"^applications/[^/]+/knowledge/(?:responsibilities|api|events|data-model|business-rules)\.md$"
)
scan_dirs = ("applications", "common", "domains", "node-contracts",
             "pipeline-templates", "commands")
scan_files = [root / "CLAUDE.md", root / "asset-index.yaml"]
for directory in scan_dirs:
    scan_files.extend(
        p for p in (root / directory).rglob("*")
        if p.is_file() and p.suffix in {".md", ".yaml"}
    )
for scan_file in scan_files:
    rel = str(scan_file.relative_to(root))
    for line_number, line in enumerate(read(scan_file).splitlines(), 1):
        for match in bare_finance_link.finditer(line):
            snippet = line[match.start():match.start() + 40]
            if any(sub in snippet for sub in allowed_finance_subdirs):
                continue
            if code_truth_file_pattern.match(rel) and f"{rel}:{line_number}" in gaps_text:
                continue
            errors.append(
                f"bare domains/finance link (missing knowledge/ level) in "
                f"{rel}:{line_number}: {match.group(0)}"
            )


# 6. Pipeline template must cover every command/contract entry.
pipeline = load_yaml(root / "pipeline-templates/jingbean-prd-v1.yaml")
pipeline_entries = {}
for section in ("nodes", "programNodes"):
    for node in pipeline.get(section, []) or []:
        node_id = node.get("id")
        contract_ref = node.get("contractRef")
        entry_command = node.get("entryCommand")
        if not node_id or not contract_ref or not entry_command:
            errors.append(f"pipeline {section} has incomplete node: {node}")
            continue
        pipeline_entries[entry_command.lstrip("/")] = node_id
        contract_path = root / contract_ref
        if not contract_path.exists():
            errors.append(f"pipeline node {node_id} references missing contract {contract_ref}")
            continue
        contract = load_yaml(contract_path)
        if contract.get("entryCommand") != entry_command:
            errors.append(
                f"pipeline node {node_id} entryCommand {entry_command} != "
                f"{contract_ref} entryCommand {contract.get('entryCommand')}"
            )

entry_map = pipeline.get("entryCommands", {}) or {}
for command_name, node_id in pipeline_entries.items():
    entry = f"/{command_name}"
    if entry_map.get(entry) != node_id:
        errors.append(f"pipeline entryCommands missing or mismatched {entry}: expected {node_id}, got {entry_map.get(entry)}")
for entry, node_id in entry_map.items():
    if entry.lstrip("/") not in pipeline_entries:
        errors.append(f"pipeline entryCommands has stale entry {entry}: {node_id}")
if set(pipeline_entries) != command_files:
    errors.append(
        "pipeline commands do not match commands/*.md: "
        f"missing={sorted(command_files - set(pipeline_entries))}, extra={sorted(set(pipeline_entries) - command_files)}"
    )

asset_contracts = set()
for section in ("scenario", "program"):
    asset_contracts.update(asset.get("nodeContracts", {}).get(section, []) or [])
disk_contracts = {str(path.relative_to(root)) for path in (root / "node-contracts").glob("*/*.yaml")}
if asset_contracts != disk_contracts:
    errors.append(
        "asset-index nodeContracts does not match disk contracts: "
        f"missing={sorted(disk_contracts - asset_contracts)}, extra={sorted(asset_contracts - disk_contracts)}"
    )


# 7. Skill frontmatter names must match directory names.
skill_paths = sorted((root / "common/skills").glob("*/SKILL.md")) + sorted((root / "domains/finance/skills").glob("*/SKILL.md"))
seen = {}
for skill_path in skill_paths:
    match = re.search(r"^name:\s*([^\n]+)", read(skill_path), re.MULTILINE)
    if not match:
        errors.append(f"{skill_path.relative_to(root)} missing frontmatter name")
        continue
    name = match.group(1).strip()
    if name != skill_path.parent.name:
        errors.append(f"{skill_path.relative_to(root)} name {name} != directory {skill_path.parent.name}")
    if name in seen:
        errors.append(f"duplicate skill name {name}: {seen[name]} and {skill_path.relative_to(root)}")
    seen[name] = skill_path.relative_to(root)


# 8. Live adapter assets must not point at pre-migration skill paths.
legacy_path_pattern = re.compile(
    r"common/skills/(?:knowledge-loader|distill-extractor|chat-intake|chat-parser|rule-graduation|"
    r"language-compliance|completeness-checker|ground-check|knowledge-distill|question-router)\b|"
    r"domains/finance/skills/(?:extract-pipeline|draft-pipeline|deliver-pipeline|scope-filter|"
    r"prd-writer|prd-reviewer|solution-design|knowledge-harvest)\b"
)
live_files = [root / "CLAUDE.md", root / "asset-index.yaml"]
for directory in ("commands", "node-contracts", "pipeline-templates", "common/skills", "domains/finance/skills"):
    live_files.extend(path for path in (root / directory).rglob("*") if path.is_file() and path.suffix in {".md", ".yaml"})
for live_file in live_files:
    for line_number, line in enumerate(read(live_file).splitlines(), 1):
        if legacy_path_pattern.search(line):
            errors.append(f"legacy skill path in {live_file.relative_to(root)}:{line_number}: {line.strip()}")


# 8b. Current assets must not describe the full architecture/code-truth scope as four apps/repos.
# Historical migration notes and explicitly named default sets may still mention the core 4 repos.
stale_scope_pattern = re.compile(
    r"全\s*4\s*(?:应用|仓|仓库)|4\s*仓库代码事实同步|四仓库代码真相|四个仓库代码真相"
)
for live_file in live_files:
    for line_number, line in enumerate(read(live_file).splitlines(), 1):
        if stale_scope_pattern.search(line):
            errors.append(f"stale four-repo full-scope wording in {live_file.relative_to(root)}:{line_number}: {line.strip()}")


# 9. Draft/output rules and deliver rules must not contradict each other.
def rule_frontmatter(rule_name):
    path = root / "rules" / rule_name
    text = read(path)
    return yaml.safe_load(text.split("---", 2)[1]) or {}

source_rule = rule_frontmatter("source-annotation.local.md")
draft_format_rule = rule_frontmatter("prd-output-format.local.md")
deliver_format_rule = rule_frontmatter("deliver-output-format.local.md")
if "deliver/final" in source_rule.get("pattern", ""):
    errors.append("source-annotation rule must not apply to deliver/final.md")
if "deliver/final" in draft_format_rule.get("pattern", ""):
    errors.append("9-section prd-output-format rule must not apply to deliver/final.md")
if "deliver/final" not in deliver_format_rule.get("pattern", ""):
    errors.append("deliver-output-format rule must apply to deliver/final.md")
post_write_prompts = "\n".join(
    hook.get("prompt", "")
    for entry in hooks.get("hooks", {}).get("PostToolUse", [])
    for hook in entry.get("hooks", [])
)
if "draft/v*.md 或 docs/prd/*/output.md" not in post_write_prompts or "交付版必须去标注" not in post_write_prompts:
    errors.append("PostToolUse source annotation prompt must skip deliver/final and mention deliver de-annotation")

knowledge_rule_text = read(root / "rules/knowledge-format.local.md")
knowledge_standard_text = read(root / "common/knowledge/standards/knowledge-format.md")
deliver_contract_text = read(root / "node-contracts/scenario/deliver.yaml")
completeness_checker_text = read(root / "common/skills/jdbean-completeness-checker/SKILL.md")
edit_prompts = "\n".join(
    hook.get("prompt", "")
    for entry in hooks.get("hooks", {}).get("PreToolUse", [])
    if entry.get("matcher") == "Edit"
    for hook in entry.get("hooks", [])
)
for label, text in (
    ("knowledge-format rule", knowledge_rule_text),
    ("knowledge-format standard", knowledge_standard_text),
    ("PreToolUse Edit prompt", edit_prompts),
):
    if "语义等价" not in text or "成熟度" not in text or "待 PM 沉淀" not in text:
        errors.append(f"{label} must support semantic-equivalent headings and maturity markers")

if "6 段交付版" not in deliver_contract_text or "nine-sections" in deliver_contract_text or "9 段" in deliver_contract_text:
    errors.append("deliver contract must use 6-section deliver format, not draft 9-section gate")
if "deliver/final 按 6" not in completeness_checker_text or "Draft/output mode: verify all 9" not in completeness_checker_text:
    errors.append("completeness-checker must explicitly support both draft 9-section and deliver 6-section modes")
deliver_command_text = read(root / "commands/deliver.md")
if "5维" in deliver_command_text or "5 维" in deliver_contract_text or "D1-D7" in deliver_command_text or "D1-D7" in deliver_contract_text:
    errors.append("deliver precondition must use Reviewer D1-D8 validation, not stale 5/7-dimension wording")
draft_command_text = read(root / "commands/draft.md")
draft_contract_text = read(root / "node-contracts/scenario/draft.yaml")
if "D1-D8" not in draft_command_text or "D1-D8" not in draft_contract_text:
    errors.append("draft command/contract must reference reviewer D1-D8 validation")
common_pack_text = read(root / "common/pack.yaml")
deliver_pipeline_text = read(root / "domains/finance/skills/jdbean-deliver-pipeline/SKILL.md")
draft_pipeline_text = read(root / "domains/finance/skills/jdbean-draft-pipeline/SKILL.md")
for checker_name in ("jdbean-terminology-verifier", "jdbean-constitution-checker"):
    if checker_name not in draft_contract_text or checker_name not in deliver_contract_text:
        errors.append(f"{checker_name} must be registered in both draft and deliver contracts")
    if checker_name not in draft_pipeline_text or checker_name not in deliver_pipeline_text:
        errors.append(f"{checker_name} must be mentioned in both draft and deliver pipelines")
if "trigger: manual" in common_pack_text and ("jdbean-terminology-verifier" in common_pack_text or "jdbean-constitution-checker" in common_pack_text):
    manual_lines = [line for line in common_pack_text.splitlines() if "trigger: manual" in line]
    if any("术语" in line or "宪法" in line for line in manual_lines):
        errors.append("terminology/constitution checkers must not be manual-only after being wired into validation wave")
asset_text = read(root / "asset-index.yaml")
if "file:line" in asset_text or "每条业务规则带 file" in read(root / "applications/_overview.md"):
    errors.append("current architecture docs must describe BR anchors as ClassName.method, not file:line")

harvest_command_text = read(root / "commands/harvest.md")
harvest_contract_text = read(root / "node-contracts/scenario/harvest.yaml")
harvest_skill_text = read(root / "domains/finance/skills/jdbean-knowledge-harvest/SKILL.md")
pipeline_text = read(root / "pipeline-templates/jingbean-prd-v1.yaml")
if "deliver/final.md），或留空" in harvest_command_text or "docs/prd/PRD-2026-001/deliver/final.md" in harvest_command_text:
    errors.append("/harvest argument hint must not point users to deliver/final.md")
for label, text in (
    ("harvest command", harvest_command_text),
    ("harvest contract", harvest_contract_text),
    ("harvest skill", harvest_skill_text),
):
    if "deliver/final.md" not in text or not ("不接受" in text or "拒绝" in text or "不能用于知识采集" in text or "非 deliver/final.md" in text):
        errors.append(f"{label} must explicitly reject deliver/final.md as harvest input")
    if "output.md" not in text or "draft/v" not in text:
        errors.append(f"{label} must direct harvest to source-annotated output.md or draft/vN.md")
if "harvestInputRequiresSourceAnnotations: true" not in pipeline_text:
    errors.append("pipeline must record that harvest input requires source annotations")

stale_code_truth_set_pattern = re.compile(
    r"responsibilities/api/events/data-model/business-rules|"
    r"responsibilities,api,events,data-model,business-rules|"
    r"\{responsibilities,api,events,data-model,business-rules\}|"
    r"api\.md / data-model\.md / events\.md 等代码真相"
)
for live_file in live_files + [root / "README.md", root / "rules/knowledge-format.local.md"]:
    for line_number, line in enumerate(read(live_file).splitlines(), 1):
        if stale_code_truth_set_pattern.search(line):
            errors.append(f"stale five-file code-truth set in {live_file.relative_to(root)}:{line_number}: {line.strip()}")

knowledge_write_flow_files = [
    root / "commands" / "intake.md",
    root / "commands" / "distill.md",
    root / "commands" / "learn.md",
    root / "commands" / "harvest.md",
    root / "common/skills/jdbean-chat-intake/SKILL.md",
    root / "common/skills/jdbean-knowledge-distill/SKILL.md",
    root / "common/skills/jdbean-rule-learning/SKILL.md",
    root / "domains/finance/skills/jdbean-knowledge-harvest/SKILL.md",
]
architecture_index_update_pattern = re.compile(r"更新.*(?:asset-index\.yaml|pack\.yaml|`asset-index\.yaml`|`pack\.yaml`)")
for flow_file in knowledge_write_flow_files:
    for line_number, line in enumerate(read(flow_file).splitlines(), 1):
        if architecture_index_update_pattern.search(line) and "不要" not in line and "不得" not in line:
            errors.append(f"knowledge write flow must not update architecture index in {flow_file.relative_to(root)}:{line_number}: {line.strip()}")


if errors:
    print("=== Asset consistency failures ===")
    for error in errors:
        print(f"❌ {error}")
    sys.exit(1)

print("✅ Asset consistency checks passed")
print(f"   commands={len(command_files)}, contracts={len(list((root / 'node-contracts').glob('*/*.yaml')))}, skills={len(skill_paths)}")
PY
