import yaml
import os

CONFIG_DIR = os.path.expanduser("~/.ish-cli")
CONFIG_PATH = os.path.join(CONFIG_DIR, "config.yaml")

def load_config():
    """Loads the configuration from the YAML file."""
    if not os.path.exists(CONFIG_PATH):
        return {}
    with open(CONFIG_PATH, "r") as f:
        return yaml.safe_load(f)

def save_config(config):
    """Saves the configuration to the YAML file."""
    if not os.path.exists(CONFIG_DIR):
        os.makedirs(CONFIG_DIR)
    with open(CONFIG_PATH, "w") as f:
        yaml.dump(config, f, default_flow_style=False)
