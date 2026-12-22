import json
from llm.llm_client import LLMClient

class StateExtractor:
    def __init__(self):
        self.llm=LLMClient()

    def extract_state(self,scene,current_memory):
        messages=[
            {
               "role": "system",
                "content": """
                You are a story state extraction assistant.

                Analyze the given scene and identify important
                changes in the story.

                Return ONLY valid JSON with these keys:

                {
                    "new_characters": [],
                    "new_relationships": [],
                    "new_events": [],
                    "new_world_facts": [],
                    "character_updates": []
                }

                Instructions:

                1. Extract only information supported by the scene.
                2. Do not invent characters, events or facts.
                3. Do not duplicate information already present in memory.
                4. Include changes to existing characters in character_updates.
                5. If there are no changes for a category, return an empty list.
                6. Return valid JSON only. Do not include Markdown fences.
                """ 
            },{
                "role": "user",
                "content": f"""
                CURRENT STORY MEMORY:

                {json.dumps(current_memory, indent=4)}

                NEWLY GENERATED SCENE:

                {scene}

                Extract the story state changes.
                """
            }

        ]
        response=self.llm.generate(messages)

        try:
            extracted_state=json.loads(response)
            return extracted_state
        
        except json.JSONDecodeError:
            raise ValueError("The model did not return valid JSON. Please try again")

