import json
import os


def set_fps_cap(fps_limit):
    # Find the standard Windows LocalAppData path for Roblox
    local_app_data = os.getenv("LOCALAPPDATA")
    if not local_app_data:
        print("Could not find LocalAppData folder.")
        return

    roblox_versions_path = os.path.join(local_app_data, "Roblox", "Versions")

    # Check if Roblox is actually installed
    if not os.path.exists(roblox_versions_path):
        print(f"Roblox folder not found at: {roblox_versions_path}")
        print("Creating a local test file instead so you can see how JSON works!")
        test_file = "test_ClientAppSettings.json"
        with open(test_file, "w") as file:
            json.dump({"DFIntTaskSchedulerTargetFps": fps_limit}, file, indent=4)
        print(f"Saved FPS limit ({fps_limit}) to {test_file}")
        return

    # Find the active version folder and apply the FPS setting
    for folder in os.listdir(roblox_versions_path):
        version_folder = os.path.join(roblox_versions_path, folder)
        if os.path.isdir(version_folder) and "RobloxPlayerBeta.exe" in os.listdir(version_folder):
            client_settings_dir = os.path.join(version_folder, "ClientSettings")
            os.makedirs(client_settings_dir, exist_ok=True)
            
            settings_file = os.path.join(client_settings_dir, "ClientAppSettings.json")
            
            # Load existing settings if the file already exists, otherwise start fresh
            settings = {}
            if os.path.exists(settings_file):
                with open(settings_file, "r") as file:
                    settings = json.load(file)
            
            # Update the specific Roblox FastFlag for FPS
            settings["DFIntTaskSchedulerTargetFps"] = int(fps_limit)
            
            with open(settings_file, "w") as file:
                json.dump(settings, file, indent=4)
                
            print(f"Successfully set FPS limit to {fps_limit} in {settings_file}")
            return

    print("Could not find RobloxPlayerBeta.exe inside the Versions folder.")


if __name__ == "__main__":
    set_fps_cap(144)