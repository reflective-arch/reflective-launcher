import json
import os

CONFIG_FILE = "launcher_extras_config.json"


def load_extras_config():
    """Loads existing extra features configuration or returns defaults."""
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "r") as file:
            return json.load(file)
    
    # Default settings for extra features
    return {
        "custom_cursor_enabled": True,
        "fast_loading_enabled": True,
        "selected_channel": "production"  # e.g., production, zintegration, etc.
    }


def save_extras_config(config):
    """Saves the current extra features configuration to disk."""
    with open(CONFIG_FILE, "w") as file:
        json.dump(config, file, indent=4)
    print("Extras configuration successfully saved!")


def toggle_extra_feature(feature_name, status: bool):
    """Turns a specific extra feature on or off."""
    config = load_extras_config()
    
    if feature_name in config:
        config[feature_name] = status
        save_extras_config(config)
        print(f"Feature '{feature_name}' has been set to: {status}")
    else:
        print(f"Error: Feature '{feature_name}' does not exist.")


if __name__ == "__main__":
    print("--- Testing Extras Handler ---")
    
    # Load and display current settings
    current_config = load_extras_config()
    print("Current Config:", current_config)
    
    # Example: Toggle fast loading off, then back on
    toggle_extra_feature("fast_loading_enabled", False)
    toggle_extra_feature("fast_loading_enabled", True)