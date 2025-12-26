"""
Script to adapt Computer Use tools from Anthropic Quickstarts to local Skills.
This script extracts the tool definitions and documentation, then saves them as Markdown skills.
"""

import os
import inspect
import sys

# Add pc_agent to path to use SkillManager
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from skill_manager import SkillManager

# Initialize SkillManager
manager = SkillManager(skills_dir="skills")

def create_computer_skill():
    """Create the 'computer' skill based on our own implementation and Anthropic's specs."""
    
    content = """# Computer Control Skill

This skill provides comprehensive control over the computer's mouse, keyboard, and screen.
It is based on the Anthropic Computer Use tool definition but adapted for Windows via pywin32.

## Actions

The agent can perform various actions using the `computer` tool (which maps to specific internal actions in this agent).
However, for this Skill definition, we expose the high-level capabilities that map to our existing ActionHandler actions.

### Available Commands

1.  **Mouse Control**
    *   `MoveResizeWindow`: Move or resize windows.
    *   `ActivateWindow`: Focus a window.
    *   `Click`: (Implemented via `LaunchApp` or specific script in future, currently use `ActivateWindow` + `TypeText` for interaction)

2.  **Keyboard Control**
    *   `TypeText`: Type text into the active window.
    *   `TypeInWindow`: Type text into a specific window.
    *   `SendKeys`: (Internal) Send raw key combinations.

3.  **Screen Interaction**
    *   `CaptureScreenshot`: Take a full screen screenshot.
    *   `CaptureActiveWindow`: Capture the active window.
    *   `CaptureRegion`: Capture a specific screen region.

4.  **Application Management**
    *   `LaunchApp`: Start an application.
    *   `CloseApp`: Close an application.
    *   `ListWindows`: See what's open.

## Usage Examples

### Typing in Notepad
```json
{
  "_metadata": "do",
  "action": "LaunchApp",
  "app": "notepad"
}
```
Wait for it to open...
```json
{
  "_metadata": "do",
  "action": "TypeText",
  "text": "Hello from the Computer Skill!"
}
```

### Taking a Screenshot
```json
{
  "_metadata": "do",
  "action": "CaptureScreenshot",
  "save_path": "C:\\\\Users\\\\User\\\\Desktop\\\\screen.png"
}
```

### managing Windows
```json
{
  "_metadata": "do",
  "action": "ListWindows"
}
```
Then pick a window to activate:
```json
{
  "_metadata": "do",
  "action": "ActivateWindow",
  "window_title": "Untitled - Notepad"
}
```
"""
    manager.install_skill("computer", content, overwrite=True)
    print("Installed 'computer' skill.")

def create_filesystem_skill():
    """Create the 'filesystem' skill."""
    content = """# Filesystem Skill

This skill provides tools for file and directory management.

## Capabilities

- **Navigation**: `OpenFileExplorer`
- **Reading**: `OpenFile` (opens in default app), `ReadFile` (internal content reading)
- **Writing**: `CreateFile` (write content to file)
- **Management**: `CopyFile`, `MoveFile`, `DeleteFile`
- **Search**: `SearchFile`

## Usage Examples

### Search for a PDF
```json
{
  "_metadata": "do",
  "action": "SearchFile",
  "file_name": "*.pdf",
  "search_path": "C:\\\\Users\\\\User\\\\Documents"
}
```

### Create a Log File
```json
{
  "_metadata": "do",
  "action": "CreateFile",
  "file_path": "C:\\\\Temp\\\\log.txt",
  "content": "Log entry 1"
}
```
"""
    manager.install_skill("filesystem", content, overwrite=True)
    print("Installed 'filesystem' skill.")

def create_browser_skill():
    """Create the 'browser' skill."""
    content = """# Browser Skill

This skill provides web browsing capabilities.

## Capabilities

- **Launch**: `OpenBrowser` (supports default, chrome, edge, firefox)
- **Navigation**: `OpenURL`
- **Search**: `SearchBrowser` (supports google, bing, baidu)

## Usage Examples

### Search Google
```json
{
  "_metadata": "do",
  "action": "SearchBrowser",
  "query": "Anthropic Computer Use",
  "browser": "chrome"
}
```

### Open a Specific Page
```json
{
  "_metadata": "do",
  "action": "OpenURL",
  "url": "https://www.python.org"
}
```
"""
    manager.install_skill("browser", content, overwrite=True)
    print("Installed 'browser' skill.")

if __name__ == "__main__":
    create_computer_skill()
    create_filesystem_skill()
    create_browser_skill()
    print("All default skills installed.")
