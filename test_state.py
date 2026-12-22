
from memory.memory_manager import MemoryManager
from state.state_extractor import StateExtractor

memory = MemoryManager("story_001")

sample_scene = """
A new person named Alex enters the room.
Alex reveals that he previously worked with the main character.
"""

extractor = StateExtractor()

result = extractor.extract_state(
    sample_scene,
    memory.get_memory()
)

print("\n===== EXTRACTED STORY STATE =====")
print(result)
