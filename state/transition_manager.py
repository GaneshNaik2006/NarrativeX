
class TransitionManager:

    def validate_transition(self, current_memory, extracted_state):

        errors = []

        required_keys = [
            "new_characters",
            "new_relationships",
            "new_events",
            "new_world_facts",
            "character_updates"
        ]

        # Check whether all required keys exist
        for key in required_keys:
            if key not in extracted_state:
                errors.append(f"Missing key: {key}")

            elif not isinstance(extracted_state[key], list):
                errors.append(f"{key} must be a list")

        if errors:
            return {
                "valid": False,
                "errors": errors
            }

        # Get existing character names
        existing_names = {
            character["name"]
            for character in current_memory["characters"]
        }

        # Check for duplicate new characters
        for character in extracted_state["new_characters"]:

            name = character.get("name")

            if not name:
                errors.append("New character is missing a name")

            elif name in existing_names:
                errors.append(
                    f"Character '{name}' already exists"
                )

        # Check character updates
        for update in extracted_state["character_updates"]:

            name = update.get("name")

            if not name:
                errors.append("Character update is missing a name")

            elif name not in existing_names:
                errors.append(
                    f"Cannot update unknown character '{name}'"
                )

        return {
            "valid": len(errors) == 0,
            "errors": errors
        }
