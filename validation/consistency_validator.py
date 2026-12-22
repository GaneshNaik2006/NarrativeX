
import json
from llm.llm_client import LLMClient


class ConsistencyValidator:

    def __init__(self):
        self.llm = LLMClient()

    def validate_consistency(
        self,
        story_plan,
        current_memory,
        scene,
        extracted_state
    ):

        messages = [
            {
                "role": "system",
                "content": """
                    You are an intelligent narrative consistency validator.

                    Your responsibility is to detect ACTUAL contradictions
                    between the existing story and a newly generated scene.

                    Follow these rules carefully:

                    1. A new character, relationship, event or world fact
                    is allowed unless it directly contradicts established information.

                    2. Information that is absent from existing memory
                    must NOT automatically be considered a contradiction.

                    3. A character can have multiple relationships unless
                    the existing story explicitly establishes otherwise.

                    4. A dead character can be remembered, discussed,
                    mentioned in flashbacks, dreams or memories.

                    5. Seeing a stranger who resembles a dead character
                    is NOT automatically a contradiction.

                    6. A contradiction exists only when new information
                    directly conflicts with an established story fact.

                    7. Allow reasonable character development and
                    naturally introduced plot developments.

                    8. Do not invent contradictions or make unsupported assumptions.

                    9. If information is ambiguous, do not automatically
                    reject the scene. Mention the uncertainty in the explanation.

                    Return ONLY valid JSON in this exact structure:

                    {
                        "consistent": true,
                        "issues": [],
                        "explanation": "Explanation of your assessment"
                    }

                    If actual contradictions exist:
                    - Set consistent to false.
                    - Put each issue in the issues list as a string.
                    - Clearly explain which established fact is contradicted.

                    If no actual contradictions exist:
                    - Set consistent to true.
                    - Return an empty issues list.
                """
            },
            {
                "role": "user",
                "content": f"""
                APPROVED STORY PLAN:

                {story_plan}

                CURRENT STORY MEMORY:

                {json.dumps(current_memory, indent=4)}

                NEW SCENE:

                {scene}

                EXTRACTED STATE CHANGES:

                {json.dumps(extracted_state, indent=4)}

                Check whether the new scene is consistent
                with the existing story.
                """
            }
        ]

        response = self.llm.generate(messages)

        try:
            result = json.loads(response)

            if not isinstance(result, dict):
                raise ValueError("Invalid validation response")

            if not isinstance(result.get("consistent"), bool):
                raise ValueError("Missing or invalid consistency status")

            if not isinstance(result.get("issues"), list):
                raise ValueError("Issues must be a list")

            if not isinstance(result.get("explanation"), str):
                raise ValueError("Explanation must be a string")

            return result

        except json.JSONDecodeError:
            raise ValueError(
                "The model did not return valid JSON."
            )
