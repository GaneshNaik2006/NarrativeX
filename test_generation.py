from memory.memory_manager import MemoryManager
from context.context_builder import ContextBuilder
from generation.scene_generator import SceneGenerator

memory=MemoryManager("story_001")

story_plan = """
A story about friendship, trust and sacrifice.
"""

builder=ContextBuilder(memory)
context=builder.build_context(story_plan)
generator=SceneGenerator()

scene=generator.generate_scene(
    story_plan,context,1
)

print("\n===== GENERATED SCENE 1 =====\n")
print(scene)