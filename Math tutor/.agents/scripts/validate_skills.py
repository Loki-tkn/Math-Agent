import os
import re
import sys

SKILLS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "skills"))

REQUIRED_SECTIONS = [
    "## Goal",
    "## Knowledge",
    "## Instructions",
    "## Output Format",
    "## Constraints"
]

def check_skill(skill_dir):
    skill_name = os.path.basename(skill_dir)
    skill_file_path = os.path.join(skill_dir, "SKILL.md")
    
    # Check for typo file names
    typo_files = [f for f in os.listdir(skill_dir) if f.lower() == "skil.md" and f != "SKILL.md"]
    if typo_files:
        print(f"[FAIL] {skill_name}: Found typo file name '{typo_files[0]}'. Must be 'SKILL.md'.")
        return False

    if not os.path.exists(skill_file_path):
        print(f"[FAIL] {skill_name}: SKILL.md does not exist.")
        return False
        
    with open(skill_file_path, "r", encoding="utf-8") as f:
        content = f.read()
        
    errors = []
    
    # Verify YAML Frontmatter
    frontmatter_match = re.match(r"^---\s*\n(.*?)\n---\s*\n", content, re.DOTALL)
    if not frontmatter_match:
        errors.append("Missing or malformed YAML frontmatter (needs triple dashes: ---)")
    else:
        fm_content = frontmatter_match.group(1)
        if "name:" not in fm_content:
            errors.append("YAML frontmatter missing 'name:' field")
        if "description:" not in fm_content:
            errors.append("YAML frontmatter missing 'description:' field")
            
    # Verify Required Sections
    for section in REQUIRED_SECTIONS:
        if section not in content:
            errors.append(f"Missing section header '{section}'")
            
    if errors:
        print(f"[FAIL] {skill_name}:")
        for err in errors:
            print(f"  - {err}")
        return False
        
    print(f"[PASS] {skill_name}: SKILL.md validated successfully.")
    return True

def main():
    if not os.path.exists(SKILLS_DIR):
        print(f"[ERROR] Skills directory not found at {SKILLS_DIR}")
        sys.exit(1)
        
    skills = [os.path.join(SKILLS_DIR, d) for d in os.listdir(SKILLS_DIR) if os.path.isdir(os.path.join(SKILLS_DIR, d))]
    
    print("=== Validating Agent Skills ===")
    all_passed = True
    for s in skills:
        if not check_skill(s):
            all_passed = False
            
    print("===============================")
    if all_passed:
        print("All agent skills validated successfully!")
        sys.exit(0)
    else:
        print("Some agent skills failed validation.")
        sys.exit(1)

if __name__ == "__main__":
    main()
