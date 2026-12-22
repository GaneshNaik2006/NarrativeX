from llm.llm_client import LLMClient

class SceneGenerator:
    def __init__(self):
        self.llm=LLMClient()

    def generate_scene(self,story_plan,context,scene_number):
        messages = [
            {
                "role": "system",
                "content": """
                You are a professional long-form story writer.

                Your task is to generate one scene at a time.

                Follow the approved story blueprint.

                Use the provided story context to maintain
                consistency with previous scenes.

                Do not contradict established characters,
                relationships, events or world facts.

                Do not unnecessarily change established story details.

                Make the scene engaging and coherent.

                Generate only the requested scene.
                """
            },
            {
                "role": "user",
                "content": f"""
                APPROVED STORY BLUEPRINT:

                {story_plan}

                CURRENT STORY CONTEXT:

                {context}

                Generate Scene {scene_number}.
                """
            }
        ]

        scene=self.llm.generate(messages)

        return scene