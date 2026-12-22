
from memory.memory_manager import MemoryManager
from state.transition_manager import TransitionManager

memory = MemoryManager("story_001")

current_memory = memory.get_memory()

extracted_state = {
    "new_characters": [
        {"name": "Alex", "age": 25}
    ],
    "new_relationships": [],
    "new_events": [],
    "new_world_facts": [],
    "character_updates": []
}

manager = TransitionManager()

result = manager.validate_transition(
    current_memory,
    extracted_state
)

print("\n===== TRANSITION VALIDATION =====")
print(result)
