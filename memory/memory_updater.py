
import copy
import json
import os
import tempfile


class MemoryUpdater:

    def __init__(self, memory_manager):
        self.memory_manager = memory_manager

    def update_memory(self, extracted_state, scene,scene_number):

        # Create a separate copy of existing memory
        updated_memory = copy.deepcopy(
            self.memory_manager.get_memory()
        )

        # Add new characters without duplicates
        for character in extracted_state["new_characters"]:

            name = character.get("name")

            existing_names = {
                item["name"].casefold()
                for item in updated_memory["characters"]
                if isinstance(item.get("name"), str)
            }

            if name.casefold() not in existing_names:
                updated_memory["characters"].append(character)

        # Add new relationships without exact duplicates
        for relationship in extracted_state["new_relationships"]:

            if relationship not in updated_memory["relationships"]:
                updated_memory["relationships"].append(relationship)

        # Add new events without exact duplicates
        for event in extracted_state["new_events"]:

            if event not in updated_memory["events"]:
                updated_memory["events"].append(event)

        # Add new world facts without exact duplicates
        for fact in extracted_state["new_world_facts"]:

            if fact not in updated_memory["world_facts"]:
                updated_memory["world_facts"].append(fact)

        # Update existing characters
        for update in extracted_state["character_updates"]:

            character_name = update.get("name")

            changes = update.copy()
            changes.pop("name", None)

            for character in updated_memory["characters"]:

                if character["name"] == character_name:
                    character.update(changes)
                    break

        # Add the generated scene
        updated_memory["scenes"].append(scene)

        updated_memory["scene_metadata"].append({
            "scene_id": f"scene_{scene_number:04d}",
            "scene_number": scene_number
        })

        # Save changes safely using a temporary file
        memory_file = self.memory_manager.memory_file

        directory = os.path.dirname(memory_file)

        temp_path = None

        try:

            with tempfile.NamedTemporaryFile(
                mode="w",
                encoding="utf-8",
                dir=directory,
                delete=False
            ) as file:

                temp_path = file.name

                json.dump(
                    updated_memory,
                    file,
                    indent=4
                )

            # Replace old memory only after successful saving
            os.replace(temp_path, memory_file)

            # Update in-memory dictionary
            self.memory_manager.memory = updated_memory

            return True

        except Exception:

            if temp_path and os.path.exists(temp_path):
                os.remove(temp_path)

            raise
