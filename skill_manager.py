"""Skill Manager for managing AI skills in the agent."""

import os
import glob
import json
import shutil
from typing import List, Dict, Optional, Any
from dataclasses import dataclass


@dataclass
class Skill:
    """Represents an AI skill."""
    name: str
    description: str
    content: str
    path: str
    metadata: Dict[str, Any]


class SkillManager:
    """
    Manages loading, reading, and installing skills.
    Skills are markdown files stored in the 'skills' directory.
    """

    def __init__(self, skills_dir: str = "skills"):
        self.skills_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), skills_dir)
        self._ensure_skills_dir()

    def _ensure_skills_dir(self):
        """Ensure the skills directory exists."""
        if not os.path.exists(self.skills_dir):
            os.makedirs(self.skills_dir)

    def list_skills(self) -> List[Dict[str, str]]:
        """List all available skills."""
        skills = []
        pattern = os.path.join(self.skills_dir, "*.md")
        
        for file_path in glob.glob(pattern):
            filename = os.path.basename(file_path)
            name = os.path.splitext(filename)[0]
            
            # Simple parsing of the first few lines for description
            description = "No description available"
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read(500)  # Read first 500 chars
                    # Try to find a description in the content
                    lines = content.split('\n')
                    for line in lines:
                        if line.strip() and not line.startswith('#'):
                            description = line.strip()[:100] + "..."
                            break
            except Exception:
                pass
                
            skills.append({
                "name": name,
                "description": description,
                "path": file_path
            })
            
        return skills

    def read_skill(self, skill_name: str) -> Optional[Skill]:
        """Read a specific skill by name."""
        file_path = os.path.join(self.skills_dir, f"{skill_name}.md")
        
        if not os.path.exists(file_path):
            return None
            
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                
            return Skill(
                name=skill_name,
                description="Loaded skill",
                content=content,
                path=file_path,
                metadata={}
            )
        except Exception as e:
            print(f"Error reading skill {skill_name}: {e}")
            return None

    def install_skill(self, name: str, content: str, overwrite: bool = False) -> bool:
        """Install a new skill from content string."""
        file_path = os.path.join(self.skills_dir, f"{name}.md")
        
        if os.path.exists(file_path) and not overwrite:
            return False
            
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            return True
        except Exception as e:
            print(f"Error installing skill {name}: {e}")
            return False

    def import_skill_from_file(self, src_path: str, name: Optional[str] = None) -> bool:
        """Import a skill from an existing file."""
        if not os.path.exists(src_path):
            return False
            
        if name is None:
            name = os.path.splitext(os.path.basename(src_path))[0]
            
        dst_path = os.path.join(self.skills_dir, f"{name}.md")
        
        try:
            shutil.copy2(src_path, dst_path)
            return True
        except Exception as e:
            print(f"Error importing skill {name}: {e}")
            return False
