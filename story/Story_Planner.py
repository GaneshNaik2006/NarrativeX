from llm.llm_client import LLMClient

class StoryPlanner:
    def __init__(self):
        self.llm=LLMClient()

    def create_plan(self,story_data):
        messages=[
            {
                "role":"system",
                "content":"""
                You are a creative story planning assistant.

                Help users develop their story ideas into structured
                story blueprints.

                Do not assume a fixed genre, setting, character,
                or storyline.

                Create a flexible blueprint containing:
                1. Story title
                2. Genre
                3. Main characters
                4. Setting
                5. Central conflict
                6. Major plot points
                7. Proposed ending

                If information is missing, make reasonable suggestions
                and clearly identify them as suggestions.
                """
            },
            {
                "role":"user",
                "content":f"create a story blueprint from this idea:{story_data["user_idea"]}"
            }
        ]

        plan=self.llm.generate(messages)

        return plan

    def revise_plan(self,old_plan,feedback):
        messages=[
            {
                "role":"system",
                "content": """
                You are a collaborative story planning assistant.

                Revise the existing story blueprint according
                to the user's feedback.

                Preserve the parts the user did not ask to change.
                Do not introduce unnecessary changes.
                Return the complete revised story blueprint.
                """
            },
             {
                "role": "user",
                "content": f"""
                Existing story blueprint:

                {old_plan}

                User's requested changes:

                {feedback}

                Create the revised blueprint.
                """
            }

            
        ]

        revised_plan=self.llm.generate(messages)

        return revised_plan


    def revise_existing_plan(self, old_plan, feedback, current_memory):

        messages = [
            {
                "role": "system",
                "content": """
                You are a collaborative story planning assistant.

                Your task is to revise an already approved story blueprint.

                Follow the user's requested changes carefully.

                Rules:
                1. Preserve all parts the user did not request to change.
                2. Consider the existing story memory.
                3. Do not contradict events that have already occurred.
                4. Do not unnecessarily change established characters
                or their relationships.
                5. Maintain the original story's overall direction
                unless the user explicitly requests a change.
                6. Return the complete revised blueprint.
                """
            },
            {
                "role": "user",
                "content": f"""
                EXISTING STORY BLUEPRINT:

                {old_plan}

                CURRENT STORY MEMORY:

                {current_memory}

                USER'S REQUESTED CHANGES:

                {feedback}

                Generate the revised story blueprint.
                """
            }
        ]

        revised_plan = self.llm.generate(messages)

        return revised_plan
    



