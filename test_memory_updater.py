
from memory.memory_manager import MemoryManager
from memory.memory_updater import MemoryUpdater

memory = MemoryManager("memory_test_001")

# Add an existing character
memory.add_character({
    "name": "Alex",
    "age": 25,
    "location": "Delhi"
})

updater = MemoryUpdater(memory)

extracted_state = {
    "new_characters": [
        {
            "name": "ALEX",
            "age": 25
        },
        {
            "name": "Mike",
            "age": 28,
            "location": "London"
        }
    ],

    "new_relationships": [
        {
            "character_1": "Alex",
            "character_2": "Mike",
            "relationship": "Friends"
        }
    ],

    "new_events": [
        {
            "description": "Alex met Mike."
        }
    ],

    "new_world_facts": [
        {
            "fact": "The story takes place in London."
        }
    ],

    "character_updates": [
        {
            "name": "Alex",
            "age": 26,
            "location": "London"
        }
    ]
}

scene = "Alex met Mike in London."

result = updater.update_memory(
    extracted_state,
    scene,1
)

print("\n===== UPDATE RESULT =====")
print(result)

print("\n===== UPDATED MEMORY =====")
print(memory.get_memory())
