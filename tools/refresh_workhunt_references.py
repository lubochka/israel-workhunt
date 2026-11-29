"""Synchronize only shared English authorities and empty templates; never private state."""
import argparse
import json
import os
import re
import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROVIDERS = (".agents", ".claude", ".kiro")


def packages(root=ROOT):
    return sorted([p for base in ("docs/skills", "skills") for p in (root / base).glob("workhunt-*") if (p / "SKILL.md").is_file()])


def plan(root=ROOT):
    root = Path(root)
    template = json.loads((root / "templates/profile.template.json").read_text(encoding="utf-8"))
    if template.get("configured") is not False or any(template.get(k) for k in ("name", "headline", "identity", "capabilities", "experience", "education", "languages", "tracks", "eligible_countries", "location_pattern")):
        raise ValueError("Shared profile template must remain empty and unconfigured")
    empty_location_policy = {"base_country": None, "work_path": None, "exclude_required_foreign_conditions": [], "unknown_eligibility": None, "candidate_legal_status": "unknown", "provenance": {}}
    if template.get("work_location_policy") != empty_location_policy:
        raise ValueError("Shared work-location policy must remain empty and unconfigured")
    if template.get("search_brief", {}).get("project_stack_policy") != {"configured": False, "alternatives": [], "provenance": {}}:
        raise ValueError("Shared project policy must remain empty and unconfigured")
    empty_fit_policy = {"configured": False, "id": None, "method": None, "provenance": {}, "automatic_any": [], "version_neutral": None, "base_score": None, "secondary_gap_penalty": None, "max_secondary_penalty": None, "fit_blockers": [], "blocking_technologies": []}
    if template.get("fit_policy") != empty_fit_policy or template.get("current_fit_reassessment") is not None:
        raise ValueError("Shared manual fit policy and reassessment pointer must remain empty")
    ledger = json.loads((root / "templates/profile-evidence.template.json").read_text(encoding="utf-8"))
    if any(ledger.get(key) for key in ("sources", "facts", "conflicts", "unknowns", "decisions")):
        raise ValueError("Shared evidence template must remain empty")
    manifest = json.loads((root / "templates/cv-manifest.template.json").read_text(encoding="utf-8"))
    if manifest.get("versions") or manifest.get("historical_references"):
        raise ValueError("Shared CV manifest template must remain empty")
    updates = {}
    authorities = {"MANUAL_DISCOVERY.md": "sources/MANUAL_DISCOVERY.md", "manual-discovery.json": "sources/manual-discovery.json", "context.md": "docs/skills/WORKHUNT_CONTEXT.md", "playbook.md": "JOB_SEARCH_PLAYBOOK.md", "tracking.md": "docs/skills/JOB_TRACKING.md", "opportunity-sources.json": "sources/opportunity-sources.json", "third-party-notices.md": "THIRD_PARTY_NOTICES.md", "upstream-license.txt": "sources/upstream/israel-job-search/LICENSE", "FREELANCE_PROJECT_SOURCES.md": "docs/FREELANCE_PROJECT_SOURCES.md", "REMOTE_JOB_FEEDS.md": "docs/REMOTE_JOB_FEEDS.md", "JOBSWORM_REFERENCE.md": "sources/JOBSWORM_REFERENCE.md", "jobsworm-seed-review.json": "sources/upstream/jobsworm/seed-review.json", "jobsworm-license.txt": "sources/upstream/jobsworm/LICENSE", "CAREER_OPS_REFERENCE.md": "sources/CAREER_OPS_REFERENCE.md", "career-ops-license.txt": "sources/upstream/career-ops/LICENSE"}
    authorities.update({
        "CAREER_REPOSITORY_ADAPTATION.md": "sources/CAREER_REPOSITORY_ADAPTATION.md",
        "ai-job-search-license.txt": "sources/upstream/ai-job-search/LICENSE",
        "community-portals-license.txt": "sources/upstream/community-portals/LICENSE",
    })
    added_references = {
        "FIT_POLICY.md": "docs/FIT_POLICY.md",
        "AIHAWK_REFERENCE.md": "sources/AIHAWK_REFERENCE.md",
        "JOBSPY_REFERENCE.md": "sources/JOBSPY_REFERENCE.md",
        "aihawk-license.txt": "sources/upstream/aihawk/LICENSE",
        "aihawk-notice.txt": "sources/upstream/aihawk/NOTICE",
        "aihawk-source-inventory.json": "sources/upstream/aihawk/source-inventory.json",
        "jobspy-license.txt": "sources/upstream/jobspy/LICENSE",
        "FORMFILLA_REFERENCE.md": "sources/FORMFILLA_REFERENCE.md",
        "formfilla-license.txt": "sources/upstream/formfilla/LICENSE",
    }
    authorities.update(added_references)
    added_targets = {(root / source).resolve(): dest for dest, source in added_references.items()}
    authority_targets = {(root / source).resolve(): dest for dest, source in authorities.items()}
    method_origins = ("career-ops", "ai-job-search", "community-portals", "aihawk", "jobspy", "formfilla")
    for package in packages(root):
        for dest, source in authorities.items():
            text = (root / source).read_text(encoding="utf-8")
            if dest == "context.md":
                text = text.replace("[profile setup](../../skills/workhunt-configure-profile/SKILL.md)", "the `workhunt-configure-profile` skill")
                text = text.replace("(../../JOB_SEARCH_PLAYBOOK.md)", "(playbook.md)").replace("(JOB_TRACKING.md)", "(tracking.md)")
            elif dest == "tracking.md":
                text = text.replace("(WORKHUNT_CONTEXT.md#", "(context.md#")
            elif dest == "MANUAL_DISCOVERY.md":
                guide = os.path.relpath(root / "sources/ANGULAR_COMPANIES_ISRAEL.md", package / "references").replace("\\", "/")
                text = text.replace("(ANGULAR_COMPANIES_ISRAEL.md)", "(" + guide + ")")
            elif dest == "third-party-notices.md":
                text = text.replace("(sources/upstream/israel-job-search/LICENSE)", "(upstream-license.txt)")
                text = text.replace("(sources/upstream/jobsworm/LICENSE)", "(jobsworm-license.txt)")
                text = text.replace("(sources/JOBSWORM_REFERENCE.md)", "(JOBSWORM_REFERENCE.md)")
                text = text.replace("(sources/upstream/career-ops/LICENSE)", "(career-ops-license.txt)")
                text = text.replace("(sources/CAREER_OPS_REFERENCE.md)", "(CAREER_OPS_REFERENCE.md)")
                text = text.replace("(sources/CAREER_REPOSITORY_ADAPTATION.md)", "(CAREER_REPOSITORY_ADAPTATION.md)")
                for origin in method_origins:
                    text = text.replace("(sources/upstream/" + origin + "/LICENSE)", "(" + origin + "-license.txt)")
            elif dest == "CAREER_REPOSITORY_ADAPTATION.md":
                text = text.replace("(../docs/FIT_POLICY.md)", "(FIT_POLICY.md)")
                for origin in method_origins:
                    text = text.replace("(upstream/" + origin + "/LICENSE)", "(" + origin + "-license.txt)")
                for relative in set(re.findall(r"\]\((\.\./(?:docs|skills)/[^)]+)\)", text)):
                    target, separator, anchor = relative.partition("#")
                    local = os.path.relpath((root / "sources" / target).resolve(), package / "references").replace("\\", "/")
                    text = text.replace("(" + relative + ")", "(" + local + separator + anchor + ")")
            elif dest == "JOBSWORM_REFERENCE.md":
                text = text.replace("(upstream/jobsworm/LICENSE)", "(jobsworm-license.txt)")
                text = text.replace("(upstream/jobsworm/seed-review.json)", "(jobsworm-seed-review.json)")
            elif dest == "jobsworm-seed-review.json":
                receipt = json.loads(text)
                receipt["upstream"]["license_file"] = "jobsworm-license.txt"
                text = json.dumps(receipt, ensure_ascii=False, indent=2) + "\n"
            elif dest == "manual-discovery.json":
                catalog = json.loads(text)
                for item in catalog["sources"]:
                    provenance = item.get("directory_provenance", {})
                    if provenance.get("license_file") == "upstream/jobsworm/LICENSE":
                        provenance["license_file"] = "jobsworm-license.txt"
                text = json.dumps(catalog, ensure_ascii=False, indent=2) + "\n"
            elif dest == "opportunity-sources.json":
                catalog = json.loads(text)
                for item in catalog["sources"]:
                    if item.get("guide"):
                        item["guide"] = Path(item["guide"]).name
                    provenance = item.get("directory_provenance", {})
                    if provenance.get("retained_notice") == "upstream/career-ops/LICENSE":
                        provenance["retained_notice"] = "career-ops-license.txt"
                    if provenance.get("retained_notice") == "upstream/aihawk/LICENSE":
                        provenance["retained_notice"] = "aihawk-license.txt"
                    if provenance.get("retained_additional_notice") == "upstream/aihawk/NOTICE":
                        provenance["retained_additional_notice"] = "aihawk-notice.txt"
                    if provenance.get("retained_notice") == "upstream/jobspy/LICENSE":
                        provenance["retained_notice"] = "jobspy-license.txt"
                for provenance in catalog.get("repository_adaptation_provenance", []):
                    if provenance.get("additional_notice_path") == "upstream/aihawk/NOTICE":
                        provenance["additional_notice_path"] = "aihawk-notice.txt"
                    for origin in method_origins:
                        if provenance.get("license_path") == "upstream/" + origin + "/LICENSE":
                            provenance["license_path"] = origin + "-license.txt"
                text = json.dumps(catalog, ensure_ascii=False, indent=2) + "\n"
            elif dest in {"FREELANCE_PROJECT_SOURCES.md", "REMOTE_JOB_FEEDS.md"}:
                text = text.replace("(../sources/opportunity-sources.json)", "(opportunity-sources.json)")
                text = text.replace("(../sources/CAREER_OPS_REFERENCE.md)", "(CAREER_OPS_REFERENCE.md)")
                text = text.replace("(../sources/CAREER_REPOSITORY_ADAPTATION.md)", "(CAREER_REPOSITORY_ADAPTATION.md)")
            elif dest == "CAREER_OPS_REFERENCE.md":
                text = text.replace("(upstream/career-ops/LICENSE)", "(career-ops-license.txt)")
                text = text.replace("(../docs/REMOTE_JOB_FEEDS.md)", "(REMOTE_JOB_FEEDS.md)")
            if dest in {"CAREER_OPS_REFERENCE.md", "MANUAL_DISCOVERY.md"}:
                # Canonical focused and runtime packages have different depths.
                # Resolve these shared-guide links before provider packaging.
                for name in ("workhunt-import-job-alerts", "workhunt-plan-skill-gaps"):
                    target = root / "docs/skills" / name / "SKILL.md"
                    relative = os.path.relpath(target, package / "references").replace("\\", "/")
                    text = text.replace(f"(../docs/skills/{name}/SKILL.md)", f"({relative})")
            if dest == "aihawk-source-inventory.json":
                text = text.replace('"../../AIHAWK_REFERENCE.md"', '"AIHAWK_REFERENCE.md"')
            if dest.endswith(".md"):
                def rewrite_added_reference(match):
                    target, separator, fragment = match[1].partition("#")
                    if not target or "://" in target:
                        return match[0]
                    resolved = ((root / source).parent / target).resolve()
                    mapped = added_targets.get(resolved)
                    if dest in {"AIHAWK_REFERENCE.md", "JOBSPY_REFERENCE.md", "FORMFILLA_REFERENCE.md"}:
                        mapped = authority_targets.get(resolved, mapped)
                        if mapped is None and resolved.is_relative_to(root.resolve()):
                            mapped = os.path.relpath(resolved, package / "references").replace("\\", "/")
                    if mapped is None and resolved.is_file() and any(resolved.is_relative_to((root / base).resolve()) for base in ("docs/skills", "skills")):
                        mapped = os.path.relpath(resolved, package / "references").replace("\\", "/")
                    if mapped is None:
                        return match[0]
                    return "](" + mapped + separator + fragment + ")"
                text = re.sub(r"\]\(([^)]+)\)", rewrite_added_reference, text)
            updates[package / "references" / dest] = text.encode("utf-8")
        if package.name == "workhunt-search":
            updates[package / "assets/profile.example.json"] = (root / "templates/profile.template.json").read_bytes()
        if package.name == "workhunt-configure-profile":
            for source in (root / "templates").iterdir():
                if source.is_file():
                    data = source.read_bytes()
                    if source.name == "search-request.template.md":
                        data = data.replace(b"(../workhunt_prompt.md)", b"(../../../workhunt_prompt.md)")
                    updates[package / "assets" / source.name] = data
    return updates


def refresh(root=ROOT, check=False):
    import install_workhunt_skills as installer
    root = Path(root).resolve()
    updates = plan(root)
    changes = [(path, data) for path, data in updates.items() if not path.is_file() or path.read_bytes() != data]
    if check and changes:
        raise ValueError("Shared/provider copies need refresh: " + ", ".join(str(p.relative_to(root)) for p, _ in changes[:8]))
    files, originals, _ = installer.package(root, overlays=updates)
    roots = [root / host / "skills" for host in PROVIDERS]
    for path, _ in changes:
        if path.is_symlink() or not path.resolve().is_relative_to(root):
            raise ValueError("Unsafe shared reference destination")
    for destination in roots:
        installer.plan_install(destination, files, originals, root, check, adopt_project=True)
    if not check:
        for path, data in changes:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
    for destination in roots:
        installer.install(destination, check, Path(root), adopt_project=True)
    return {"packages": len(packages(Path(root))), "changed_files": len(changes), "check_only": check}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    print(json.dumps(refresh(check=args.check)))
