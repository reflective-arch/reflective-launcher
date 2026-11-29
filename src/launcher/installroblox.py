import os
import subprocess
import urllib.request

# Official Roblox Player bootstrapper URL
ROBLOX_INSTALLER_URL = "https://setup.rbxcdn.com/RobloxPlayerLauncher.exe"
DOWNLOAD_FOLDER = os.path.join(os.getcwd(), "downloads")


def is_roblox_installed():
    """Checks if RobloxPlayerBeta.exe already exists on the PC."""
    local_app_data = os.getenv("LOCALAPPDATA")
    if not local_app_data:
        return False

    versions_path = os.path.join(local_app_data, "Roblox", "Versions")
    if not os.path.exists(versions_path):
        return False

    # Look inside each version folder to see if the game executable is there
    for folder in os.listdir(versions_path):
        exe_path = os.path.join(versions_path, folder, "RobloxPlayerBeta.exe")
        if os.path.exists(exe_path):
            return True

    return False


def download_and_install_roblox():
    """Downloads the official Roblox installer and launches it."""
    if is_roblox_installed():
        print("Roblox is already installed on your system!")
        return

    print("Roblox not found. Preparing to download installer...")
    
    # Create a 'downloads' folder if it doesn't exist yet
    os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)
    installer_path = os.path.join(DOWNLOAD_FOLDER, "RobloxPlayerLauncher.exe")

    try:
        print(f"Downloading from {ROBLOX_INSTALLER_URL}...")
        urllib.request.urlretrieve(ROBLOX_INSTALLER_URL, installer_path)
        print(f"Download complete! Saved to: {installer_path}")

        print("Starting the Roblox installer...")
        # subprocess.Popen launches the .exe file without freezing your Python script
        subprocess.Popen([installer_path])
        
    except Exception as error:
        print(f"Something went wrong during installation: {error}")


if __name__ == "__main__":
    download_and_install_roblox()