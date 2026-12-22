class ContextBuilder:
    def __init__(self,memory_manager):
        self.memory_manager=memory_manager

    def build_context(self,story_plan):
        memory=self.memory_manager.get_memory()

        context= f"""
        STORY BLUEPRINT:

        {story_plan}


        CURRENT STORY MEMORY:

        Characters:
        {memory["characters"]}

        Relationships:
        {memory["relationships"]}

        Important Events:
        {memory["events"]}

        World Facts:
        {memory["world_facts"]}

        Previous Scenes:
        {memory["scenes"]} 
        
        """

        return context