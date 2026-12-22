
from memory.memory_manager import MemoryManager
from agent.narrative_agent import NarrativeAgent

memory = MemoryManager("story_001")

story_plan = """
Use the approved story blueprint from your project here.
"""

agent = NarrativeAgent(
    memory_manager=memory,
    max_retries=2
)

agent.run_story(
    story_plan=story_plan,
    scene_count=2
)

print("\n===== FINAL STORY MEMORY =====")
print(memory.get_memory())
