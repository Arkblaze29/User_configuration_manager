def add_setting(setting, key_value):
    lowercase_key_value = tuple(map(str.lower, key_value))
    key, value = lowercase_key_value
    if key in setting:
        return (
            f"Setting '{key}' already exists! Cannot add a new setting with this name."
        )
    else:
        setting[key] = value
        return f"Setting '{key}' added with value '{value}' successfully!"


def update_setting(setting, key_value):
    lowercase_key_value = tuple(map(str.lower, key_value))
    key, value = lowercase_key_value
    if key in setting:
        setting[key] = value
        return f"Setting '{key}' updated to '{value}' successfully!"
    else:
        return f"Setting '{key}' does not exist! Cannot update a non-existing setting."


def delete_setting(setting, key):
    key = key.lower()
    if key in setting:
        setting.pop(key)
        return f"Setting '{key}' deleted successfully!"
    else:
        return "Setting not found!"


def view_settings(setting):
    if not setting:
        return "No settings available."
    else:
        current_settings = "Current User Settings:\n"
        for key, value in setting.items():
            current_settings += f"{key.capitalize()}: {value}\n"
        return current_settings
