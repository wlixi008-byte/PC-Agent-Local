"""
Script to batch import skills from .claude/skills directory.
"""

import os
import shutil
import sys

# Add pc_agent to path to use SkillManager
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from skill_manager import SkillManager

def import_claude_skills():
    source_dir = r"C:\Users\Administrator\.claude\skills"
    manager = SkillManager(skills_dir="skills")
    
    if not os.path.exists(source_dir):
        print(f"Error: Source directory not found: {source_dir}")
        return

    print(f"Scanning skills in {source_dir}...")
    
    imported_count = 0
    failed_count = 0
    
    for item in os.listdir(source_dir):
        item_path = os.path.join(source_dir, item)
        if os.path.isdir(item_path):
            skill_file = os.path.join(item_path, "SKILL.md")
            if os.path.exists(skill_file):
                skill_name = item
                print(f"Found skill: {skill_name}")
                
                try:
                    # Read content
                    with open(skill_file, 'r', encoding='utf-8') as f:
                        content = f.read()
                    
                    # Install using manager
                    if manager.install_skill(skill_name, content, overwrite=True):
                        print(f"  -> Imported successfully as {skill_name}.md")
                        imported_count += 1
                    else:
                        print(f"  -> Failed to import {skill_name}")
                        failed_count += 1
                        
                except Exception as e:
                    print(f"  -> Error importing {skill_name}: {e}")
                    failed_count += 1
            else:
                print(f"Skipping {item}: No SKILL.md found")
                
    print(f"\nImport Summary:")
    print(f"Total Imported: {imported_count}")
    print(f"Total Failed: {failed_count}")

if __name__ == "__main__":
    import_claude_skills()
