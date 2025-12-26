# Power Control Skill

This skill allows the agent to manage the computer's power state, including shutting down, restarting, and cancelling scheduled power actions.

## Capabilities
- Shutdown the computer with a countdown timer.
- Restart the computer with a countdown timer.
- Cancel a scheduled shutdown or restart.

## Usage
The skill is implemented in `power_control.py`.

### Shutdown
```bash
python power_control.py shutdown --timeout 60
```

### Restart
```bash
python power_control.py restart --timeout 60
```

### Cancel
```bash
python power_control.py cancel
```
