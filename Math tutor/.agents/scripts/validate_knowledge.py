import os
import re
import sys

KNOWLEDGE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "knowledge"))

def get_all_kb_files(root_dir):
    kb_files = {}
    for root, dirs, files in os.walk(root_dir):
        for f in files:
            if f.endswith(".md"):
                base_name = f[:-3]
                kb_files[base_name] = os.path.join(root, f)
    return kb_files

def validate_names_and_paths(root_dir):
    issues = []
    # Check directory and file names for spaces/case conventions
    for root, dirs, files in os.walk(root_dir):
        # Check subdirectories
        for d in dirs:
            if " " in d:
                issues.append(f"Directory contains spaces: '{os.path.join(root, d)}'")
            if d.lower() != d:
                issues.append(f"Directory contains uppercase letters: '{os.path.join(root, d)}'")
        # Check files
        for f in files:
            if f.endswith(".md"):
                if " " in f:
                    issues.append(f"File name contains spaces: '{os.path.join(root, f)}'")
                if f.lower() != f:
                    issues.append(f"File name contains uppercase letters: '{os.path.join(root, f)}'")
    return issues

def validate_frontmatter_and_links(root_dir, all_kb_files):
    issues = []
    
    for base_name, filepath in all_kb_files.items():
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
            
        rel_path = os.path.relpath(filepath, root_dir)
        
        # Verify YAML Frontmatter
        frontmatter_match = re.match(r"^---\s*\n(.*?)\n---\s*\n", content, re.DOTALL)
        if not frontmatter_match:
            issues.append(f"{rel_path}: Missing or malformed YAML frontmatter (needs triple dashes: ---)")
            continue
            
        fm_content = frontmatter_match.group(1)
        fm_lines = [line.strip() for line in fm_content.split("\n") if line.strip()]
        
        fm_dict = {}
        # Simple YAML parse for key-value
        current_key = None
        for line in fm_lines:
            if line.startswith("-") and current_key:
                val = line[1:].strip().strip('"').strip("'")
                fm_dict[current_key].append(val)
            elif ":" in line:
                key, val = line.split(":", 1)
                key = key.strip()
                val = val.strip().strip('"').strip("'")
                if val == "":
                    fm_dict[key] = []
                    current_key = key
                else:
                    fm_dict[key] = val
                    current_key = None
                    
        # Check required fields
        if "title" not in fm_dict:
            issues.append(f"{rel_path}: Missing 'title' field in frontmatter")
        if "category" not in fm_dict:
            issues.append(f"{rel_path}: Missing 'category' field in frontmatter")
            
        # Check related links
        if "related" in fm_dict:
            related_items = fm_dict["related"]
            if isinstance(related_items, list):
                for item in related_items:
                    if item not in all_kb_files:
                        issues.append(f"{rel_path}: Broken reference under 'related': '{item}' (no file '{item}.md' found)")
                        
    return issues

def main():
    if not os.path.exists(KNOWLEDGE_DIR):
        print(f"[ERROR] Knowledge directory not found at {KNOWLEDGE_DIR}")
        sys.exit(1)
        
    print("=== Validating Knowledge Base ===")
    
    # 1. Naming & Case validations
    naming_issues = validate_names_and_paths(KNOWLEDGE_DIR)
    
    # 2. Gather all MD files
    all_kb_files = get_all_kb_files(KNOWLEDGE_DIR)
    
    # 3. Check frontmatter & cross-linking
    linking_issues = validate_frontmatter_and_links(KNOWLEDGE_DIR, all_kb_files)
    
    all_issues = naming_issues + linking_issues
    
    if all_issues:
        print(f"Failed validation with {len(all_issues)} issues:")
        for issue in all_issues:
            print(f"  - {issue}")
        sys.exit(1)
        
    print(f"Successfully validated {len(all_kb_files)} knowledge markdown files.")
    print("All file/folder naming conventions and related-links validations passed!")
    sys.exit(0)

if __name__ == "__main__":
    main()
