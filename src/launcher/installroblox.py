import json
import os
import subprocess
import urllib.request

VERSION_URL = "https://clientsettingscdn.roblox.com/v2/client-version/WindowsPlayer"
CDN_BASE_URL = "https://setup-aws.rbxcdn.com"
DOWNLOAD_FOLDER = os.path.join(os.getcwd(), "downloads")


def get_roblox_exe_path():
    """Returns the full path to RobloxPlayerBeta.exe if installed, otherwise None."""
    local_app_data = os.getenv("LOCALAPPDATA")
    if not local_app_data:
        return None

    versions_path = os.path.join(local_app_data, "Roblox", "Versions")
    if not os.path.exists(versions_path):
        return None

    for folder in os.listdir(versions_path):
        exe_path = os.path.join(versions_path, folder, "RobloxPlayerBeta.exe")
        if os.path.exists(exe_path):
            return exe_path

    return None


def get_latest_installer_url():
    """Fetches the current active WindowsPlayer version hash from Roblox's API."""
    req = urllib.request.Request(VERSION_URL, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req) as response:
        data = json.loads(response.read().decode())
        version_hash = data["clientVersionUpload"]
        return f"{CDN_BASE_URL}/{version_hash}-RobloxPlayerInstaller.exe"


def download_and_install_roblox():
    """Launches Roblox if installed; otherwise downloads and runs the installer."""
    exe_path = get_roblox_exe_path()
    if exe_path:
        subprocess.Popen([exe_path, "--app"])
        return "Launched Roblox Player!"

    os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)
    installer_path = os.path.join(DOWNLOAD_FOLDER, "RobloxPlayerInstaller.exe")

    installer_url = get_latest_installer_url()
    urllib.request.urlretrieve(installer_url, installer_path)
    subprocess.Popen([installer_path])
    return "Roblox not found. Started official installer!"