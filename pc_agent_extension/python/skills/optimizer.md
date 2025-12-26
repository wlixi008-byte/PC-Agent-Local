# Optimizer Skill

This skill provides system maintenance capabilities to clean junk files, optimize registry (safely), and manage startup items to improve system performance.

## Capabilities

- **System Cleanup**: `Optimize_System`
  - Cleans User Temp files (`%TEMP%`)
  - Cleans Windows Temp & Prefetch (requires Admin)
  - Clears Recent Documents history
  - Analyzes Startup items and opens Task Manager for management

## Usage Examples

### Standard Optimization
```bash
# Run the optimization script
python optimize_system.py
```

### Note
For best results, this skill should be run with Administrator privileges, although it can perform basic cleanup without them.
