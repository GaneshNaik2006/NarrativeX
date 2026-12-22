from memory.memory_manager import MemoryManager
from context.context_builder import ContextBuilder

memory=MemoryManager("story_001")

builder=ContextBuilder(memory)

story_plan = """
A story about friendship, trust and sacrifice.
"""

context=builder.build_context(story_plan)
print(context)


