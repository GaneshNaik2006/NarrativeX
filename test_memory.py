
from memory.memory_manager import MemoryManager

memory = MemoryManager("story_001")

john = memory.find_character("John")

print("Before update:")
print(john)


success = memory.update_character(
    "John",
    {"status": "dead"}
)

print("\nUpdate successful:", success)


john = memory.find_character("John")

print("\nAfter update:")
print(john)
