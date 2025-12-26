import subprocess


def toggle_wifi(enable: bool) -> bool:
    try:
        state = "on" if enable else "off"
        subprocess.run(["netsh", "interface", "set", "interface", "Wi-Fi", f"admin={state}"], check=True)
        return True
    except Exception:
        return False


def toggle_bluetooth(enable: bool) -> bool:
    try:
        # 尝试通过PowerShell启用/禁用蓝牙（不同设备支持度存在差异）
        cmd = """
        $enable = {enable}
        $bt = Get-PnpDevice -Class Bluetooth | Where-Object {{$_.Status -ne 'Error'}}
        foreach ($d in $bt) {{
          if ($enable) {{ Enable-PnpDevice -InstanceId $d.InstanceId -Confirm:$false }}
          else {{ Disable-PnpDevice -InstanceId $d.InstanceId -Confirm:$false }}
        }}
        """.format(enable="True" if enable else "False")
        subprocess.run(["powershell", "-NoProfile", "-Command", cmd], check=True)
        return True
    except Exception:
        return False


def set_power_plan(plan: str) -> bool:
    # 计划：high_performance / balanced / power_saver
    guids = {
        "high_performance": "8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c",
        "balanced": "381b4222-f694-41f0-9685-ff5bb260df2e",
        "power_saver": "a1841308-3541-4fab-bc81-f71556f20b4a",
    }
    guid = guids.get(plan)
    if not guid:
        return False
    try:
        subprocess.run(["powercfg", "/setactive", guid], check=True)
        return True
    except Exception:
        return False

