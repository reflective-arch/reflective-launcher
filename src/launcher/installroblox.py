import os
import subprocess
import urllib.request

# Active Roblox API and CDN endpoints
VERSION_URL = "https://clientsettingscdn.roblox.com/v2/client-version/WindowsPlayer"
CDN_BASE_URL = "https://setup-aws.rbxcdn.com"
DOWNLOAD_FOLDER = os.path.join(os.getcwd(), "downloads")


def is_roblox_installed():
    """Checks if RobloxPlayerBeta.exe already exists on the PC."""
    local_app_data = os.getenv("LOCALAPPDATA")
    if not local_app_data:
        return False

    versions_path = os.path.join(local_app_data, "Roblox", "Versions")
    if not os.path.exists(versions_path):
        return False

    for folder in os.listdir(versions_path):
        exe_path = os.path.join(versions_path, folder, "RobloxPlayerBeta.exe")
        if os.path.exists(exe_path):
            return True

    return False


def get_latest_installer_url():
    """Fetches the current active WindowsPlayer version hash from Roblox's API."""
    import json
    req = urllib.request.Request(VERSION_URL, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req) as response:
        data = json.loads(response.read().decode())
        version_hash = data["clientVersionUpload"]
        return f"{CDN_BASE_URL}/{version_hash}-RobloxPlayerInstaller.exe"


def download_and_install_roblox():
    """Downloads the latest official Roblox installer and launches it."""
    if is_roblox_installed():
        print("Roblox is already installed on your system!")
        return

    os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)
    installer_path = os.path.join(DOWNLOAD_FOLDER, "RobloxPlayerInstaller.exe")

    try:
        installer_url = get_latest_installer_url()
        print(f"Downloading latest bootstrapper from {installer_url}...")
        urllib.request.urlretrieve(installer_url, installer_path)
        print("Download complete! Starting installer...")
        subprocess.Popen([installer_path])
    except Exception as error:
        print(f"Something went wrong during installation: {error}")


if __name__ == "__main__":
    download_and_install_roblox()