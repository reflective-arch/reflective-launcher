import os
import subprocess
import urllib.request

# Official Roblox Studio bootstrapper URL
STUDIO_INSTALLER_URL = "https://setup.rbxcdn.com/RobloxStudioLauncherBeta.exe"
DOWNLOAD_FOLDER = os.path.join(os.getcwd(), "downloads")


def is_studio_installed():
    """Checks if Roblox Studio already exists on the PC."""
    local_app_data = os.getenv("LOCALAPPDATA")
    if not local_app_data:
        return False

    versions_path = os.path.join(local_app_data, "Roblox", "Versions")
    if not os.path.exists(versions_path):
        return False

    # Look inside each version folder to see if the Studio executable is there
    for folder in os.listdir(versions_path):
        exe_path = os.path.join(versions_path, folder, "RobloxStudioBeta.exe")
        if os.path.exists(exe_path):
            return True

    return False


def download_and_install_studio():
    """Downloads the official Roblox Studio installer and launches it."""
    if is_studio_installed():
        print("Roblox Studio is already installed on your system!")
        return

    print("Roblox Studio not found. Preparing to download installer...")
    
    # Create a 'downloads' folder if it doesn't exist yet
    os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)
    installer_path = os.path.join(DOWNLOAD_FOLDER, "RobloxStudioLauncherBeta.exe")

    try:
        print(f"Downloading from {STUDIO_INSTALLER_URL}...")
        urllib.request.urlretrieve(STUDIO_INSTALLER_URL, installer_path)
        print(f"Download complete! Saved to: {installer_path}")

        print("Starting the Roblox Studio installer...")
        subprocess.Popen([installer_path])
        
    except Exception as error:
        print(f"Something went wrong during Studio installation: {error}")


if __name__ == "__main__":
    download_and_install_studio()