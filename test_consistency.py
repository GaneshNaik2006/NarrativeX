
from memory.memory_manager import MemoryManager
from validation.consistency_validator import ConsistencyValidator

memory = MemoryManager("story_001")

story_plan = """
A collaborative story about friendship and trust.
"""

sample_scene = """
A character enters the room and introduces himself.
"""

extracted_state = {
    "new_characters": [],
    "new_relationships": [],
    "new_events": [],
    "new_world_facts": [],
    "character_updates": []
}

validator = ConsistencyValidator()

result = validator.validate_consistency(
    story_plan,
    memory.get_memory(),
    sample_scene,
    extracted_state
)

print("\n===== CONSISTENCY VALIDATION =====")
print(result)
