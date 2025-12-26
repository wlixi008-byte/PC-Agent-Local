import sqlite3
import json
import os
import ast
from datetime import datetime
from typing import List, Dict, Any, Optional

class MemoryManager:
    """
    Manages long-term memory for the PC Agent using SQLite.
    Stores task history, preferences, and skill knowledge.
    """
    def __init__(self, db_file="pc_agent_memory.db", json_fallback="pc_agent_memory.json"):
        # Use absolute path relative to this file
        self.base_dir = os.path.dirname(os.path.abspath(__file__))
        self.db_file = os.path.join(self.base_dir, db_file)
        self.json_file = os.path.join(self.base_dir, json_fallback)
        
        # Initialize Database
        self._init_db()
        
        # Migrate from JSON if needed
        self._migrate_from_json()

    def _get_connection(self):
        return sqlite3.connect(self.db_file)

    def _init_db(self):
        """Initialize the database schema."""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        # History Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                task TEXT NOT NULL,
                action_summary TEXT,
                timestamp TEXT,
                embedding BLOB
            )
        ''')
        
        # Preferences Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS preferences (
                key TEXT PRIMARY KEY,
                value TEXT,
                updated_at TEXT
            )
        ''')
        
        # Skills Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS skills (
                name TEXT PRIMARY KEY,
                description TEXT,
                category TEXT,
                last_updated TEXT,
                usage_count INTEGER DEFAULT 0,
                content TEXT
            )
        ''')
        
        # Check if content column exists (for migration)
        try:
            cursor.execute("SELECT content FROM skills LIMIT 1")
        except sqlite3.OperationalError:
            print("Migrating skills table: adding content column...")
            try:
                cursor.execute("ALTER TABLE skills ADD COLUMN content TEXT")
                conn.commit()
            except Exception as e:
                print(f"Migration failed: {e}")
        
        conn.commit()
        conn.close()

    def save_skill(self, name: str, content: str, description: str = "", category: str = "General") -> bool:
        """Save a skill directly to the database."""
        conn = self._get_connection()
        try:
            conn.execute(
                """
                INSERT INTO skills (name, description, category, last_updated, content) 
                VALUES (?, ?, ?, ?, ?)
                ON CONFLICT(name) DO UPDATE SET
                description=excluded.description,
                category=excluded.category,
                last_updated=excluded.last_updated,
                content=excluded.content
                """,
                (name, description, category, datetime.now().isoformat(), content)
            )
            conn.commit()
            return True
        except Exception as e:
            print(f"Error saving skill {name}: {e}")
            return False
        finally:
            conn.close()

    def get_skill(self, name: str) -> Optional[Dict[str, Any]]:
        """Retrieve a skill from the database."""
        conn = self._get_connection()
        try:
            cursor = conn.execute("SELECT name, description, content, category FROM skills WHERE name = ?", (name,))
            row = cursor.fetchone()
            if row:
                return {
                    "name": row[0],
                    "description": row[1],
                    "content": row[2],
                    "category": row[3]
                }
            return None
        except Exception as e:
            print(f"Error retrieving skill {name}: {e}")
            return None
        finally:
            conn.close()

    def list_skills(self) -> List[Dict[str, str]]:
        """List all available skills from the database."""
        conn = self._get_connection()
        try:
            cursor = conn.execute("SELECT name, description FROM skills")
            return [{"name": row[0], "description": row[1]} for row in cursor.fetchall()]
        except Exception as e:
            print(f"Error listing skills: {e}")
            return []
        finally:
            conn.close()

    def _migrate_from_json(self):
        """Migrate data from legacy JSON file if DB is empty."""
        if not os.path.exists(self.json_file):
            return

        conn = self._get_connection()
        cursor = conn.cursor()
        
        # Check if history is empty
        cursor.execute("SELECT COUNT(*) FROM history")
        if cursor.fetchone()[0] > 0:
            conn.close()
            return # Already has data, assume migration done or in use

        print("Migrating memory from JSON to SQLite...")
        try:
            with open(self.json_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                
            # Migrate History
            for item in data.get("history", []):
                cursor.execute(
                    "INSERT INTO history (task, action_summary, timestamp) VALUES (?, ?, ?)",
                    (item.get("task"), item.get("action_summary"), item.get("timestamp"))
                )
                
            # Migrate Preferences
            for k, v in data.get("preferences", {}).items():
                # Value stored as JSON string to support complex types if needed, or just string
                val_str = json.dumps(v, ensure_ascii=False) if isinstance(v, (dict, list)) else str(v)
                cursor.execute(
                    "INSERT OR REPLACE INTO preferences (key, value, updated_at) VALUES (?, ?, ?)",
                    (k, val_str, datetime.now().isoformat())
                )
                
            # Migrate Skills
            for name, info in data.get("skills", {}).items():
                cursor.execute(
                    "INSERT OR REPLACE INTO skills (name, description, category, last_updated) VALUES (?, ?, ?, ?)",
                    (name, info.get("description"), info.get("category"), info.get("last_updated"))
                )
                
            conn.commit()
            print("Migration complete.")
        except Exception as e:
            print(f"Error during migration: {e}")
        finally:
            conn.close()

    def add_history(self, task: str, action_summary: str):
        """Add a completed task to history."""
        conn = self._get_connection()
        try:
            conn.execute(
                "INSERT INTO history (task, action_summary, timestamp) VALUES (?, ?, ?)",
                (task, action_summary, datetime.now().isoformat())
            )
            conn.commit()
        except Exception as e:
            print(f"Error adding history: {e}")
        finally:
            conn.close()

    def update_skill_knowledge(self, script_name: str, description: str, category: str):
        """Update knowledge about a specific skill script."""
        conn = self._get_connection()
        try:
            conn.execute(
                """
                INSERT INTO skills (name, description, category, last_updated) 
                VALUES (?, ?, ?, ?)
                ON CONFLICT(name) DO UPDATE SET
                description=excluded.description,
                category=excluded.category,
                last_updated=excluded.last_updated
                """,
                (script_name, description, category, datetime.now().isoformat())
            )
            conn.commit()
        except Exception as e:
            print(f"Error updating skill: {e}")
        finally:
            conn.close()

    def register_python_script(self, file_path: str):
        """
        Extract description from a python script and register it as a skill.
        """
        try:
            if not os.path.exists(file_path) or not file_path.endswith('.py'):
                return

            filename = os.path.basename(file_path)
            
            # Read file content
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # Extract description using AST or fallback
            desc = "No description available."
            try:
                tree = ast.parse(content)
                docstring = ast.get_docstring(tree)
                if docstring:
                    desc = docstring.split('\n')[0]
                else:
                    # Fallback to first comment
                    lines = content.split('\n')
                    for line in lines[:5]:
                        line = line.strip()
                        if line.startswith('#'):
                            desc = line.lstrip('#').strip()
                            break
            except:
                pass

            # Import directly to Database and delete file
            try:
                skill_name = os.path.splitext(filename)[0]
                # Format content as Markdown with Python code block
                markdown_content = f"""# {skill_name}

{desc}

```python
{content}
```
"""
                
                if self.save_skill(skill_name, markdown_content, desc, "Python Script"):
                    print(f"Skill {skill_name} saved to database successfully.")
                    try:
                        os.remove(file_path)
                        print(f"Original file {filename} deleted.")
                    except Exception as e:
                        print(f"Failed to delete {filename}: {e}")
                else:
                    print(f"Failed to save skill {skill_name} to database.")
                    return
            except Exception as e:
                print(f"Error during skill import: {e}")
                return

            # Append usage for RunSkill (optional, description already saved)
            # We don't need update_skill_knowledge here because save_skill already did it

        except Exception as e:
            print(f"Error registering script {file_path}: {e}")

    def delete_skill(self, script_name: str):
        """Delete a skill from the database."""
        conn = self._get_connection()
        try:
            conn.execute("DELETE FROM skills WHERE name = ?", (script_name,))
            conn.commit()
        except Exception as e:
            print(f"Error deleting skill: {e}")
        finally:
            conn.close()

    def set_preference(self, key: str, value: Any):
        """Set a user preference."""
        conn = self._get_connection()
        try:
            val_str = json.dumps(value, ensure_ascii=False)
            conn.execute(
                "INSERT OR REPLACE INTO preferences (key, value, updated_at) VALUES (?, ?, ?)",
                (key, val_str, datetime.now().isoformat())
            )
            conn.commit()
        except Exception as e:
            print(f"Error setting preference: {e}")
        finally:
            conn.close()

    def get_preference(self, key: str) -> Any:
        """Get a user preference."""
        conn = self._get_connection()
        try:
            cursor = conn.execute("SELECT value FROM preferences WHERE key = ?", (key,))
            row = cursor.fetchone()
            if row:
                try:
                    return json.loads(row[0])
                except:
                    return row[0]
            return None
        except Exception as e:
            print(f"Error getting preference: {e}")
            return None
        finally:
            conn.close()

    def get_relevant_context(self, current_task: str) -> str:
        """
        Retrieve relevant past tasks and user preferences to provide context.
        Uses basic keyword matching for now, but backed by SQL.
        """
        context_parts = []
        conn = self._get_connection()
        
        try:
            # 1. Add Preferences (Global Context)
            cursor = conn.execute("SELECT key, value FROM preferences")
            prefs = cursor.fetchall()
            if prefs:
                prefs_str = "User Preferences:\n"
                for k, v in prefs:
                    # Try to parse JSON value for better display, else raw string
                    try:
                        val = json.loads(v)
                    except:
                        val = v
                    prefs_str += f"- {k}: {val}\n"
                context_parts.append(prefs_str)
            
            # 2. Add Recent History
            cursor = conn.execute("SELECT task, action_summary FROM history ORDER BY id DESC LIMIT 5")
            history = cursor.fetchall()
            if history:
                history_str = "Recent Activity History:\n"
                for task, action in history:
                    history_str += f"- Task: {task}\n  Action: {action}\n"
                context_parts.append(history_str)
            
            # 3. Add Relevant Skills (SQL LIKE search)
            # Split task into keywords (naive approach)
            keywords = [w for w in current_task.lower().split() if len(w) > 3]
            if keywords:
                query = "SELECT name, description FROM skills WHERE " + " OR ".join(["description LIKE ? OR name LIKE ?"] * len(keywords))
                params = []
                for k in keywords:
                    params.extend([f"%{k}%", f"%{k}%"])
                
                cursor = conn.execute(query, params)
                skills = cursor.fetchall()
                
                if skills:
                    # Deduplicate by name
                    seen = set()
                    unique_skills = []
                    for name, desc in skills:
                        if name not in seen:
                            unique_skills.append(f"- {name}: {desc}")
                            seen.add(name)
                    
                    if unique_skills:
                        context_parts.append("Relevant Available Scripts (Long-term Memory):\n" + "\n".join(unique_skills))
                        
        except Exception as e:
            print(f"Error retrieving context: {e}")
        finally:
            conn.close()
            
        return "\n".join(context_parts)
