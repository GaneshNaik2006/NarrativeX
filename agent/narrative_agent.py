
from llm.llm_client import LLMClient

from context.context_builder import ContextBuilder
from generation.scene_generator import SceneGenerator
from state.state_extractor import StateExtractor
from state.transition_manager import TransitionManager
from validation.consistency_validator import ConsistencyValidator
from memory.memory_updater import MemoryUpdater


class NarrativeAgent:

    def __init__(self, memory_manager, max_retries=2):

        self.memory_manager = memory_manager

        self.context_builder = ContextBuilder(memory_manager)
        self.scene_generator = SceneGenerator()
        self.state_extractor = StateExtractor()
        self.transition_manager = TransitionManager()
        self.consistency_validator = ConsistencyValidator()
        self.memory_updater = MemoryUpdater(memory_manager)

        self.llm = LLMClient()

        self.max_retries = max_retries

    def revise_scene(
        self,
        story_plan,
        context,
        old_scene,
        issues,
        feedback=""
    ):

        messages = [
            {
                "role": "system",
                "content": """
                You are a professional story revision assistant.

                Your task is to correct the identified narrative
                consistency problems in a generated scene.

                Rules:

                1. Follow the approved story blueprint.
                2. Follow established facts in the current story context.
                3. Correct only the identified problems.
                4. Preserve valid characters, relationships and events.
                5. Do not treat unknown information as contradictory.
                6. Do not introduce new contradictions.
                7. Preserve the original scene's creativity.

                Return only the complete revised scene.
                """
            },
            {
                "role": "user",
                "content": f"""
                APPROVED STORY PLAN:

                {story_plan}

                CURRENT STORY CONTEXT:

                {context}

                PREVIOUS SCENE:

                {old_scene}

                VALIDATION ISSUES:

                {issues}

                USER FEEDBACK:

                {feedback}

                Revise the scene.
                """
            }
        ]

        return self.llm.generate(messages)

    
    def run_story(self, story_plan, scene_count=1):

        story_stopped = False

        # Get existing story memory
        memory = self.memory_manager.get_memory()

        # Find the next scene number
        scene_metadata = memory.get("scene_metadata", [])

        if scene_metadata:
            start_scene = max(
                item["scene_number"]
                for item in scene_metadata
            ) + 1
        else:
            start_scene = len(memory["scenes"]) + 1

        end_scene = start_scene + scene_count

        print(f"\nStarting from Scene {start_scene}")

        
        for scene_number in range(start_scene, end_scene):

            if story_stopped:
                break

            print(f"\n===== GENERATING SCENE {scene_number} =====")

            # Build context using current memory
            context = self.context_builder.build_context(story_plan)

            # Generate initial scene
            scene = self.scene_generator.generate_scene(
                story_plan,
                context,
                scene_number
            )

            automatic_retries = 0
            user_revision_used = False

            while True:

                print("\nValidating generated scene...")

                # Extract story changes
                extracted_state = self.state_extractor.extract_state(
                    scene,
                    self.memory_manager.get_memory()
                )

                # Validate extracted state structure
                transition_result = self.transition_manager.validate_transition(
                    self.memory_manager.get_memory(),
                    extracted_state
                )

                if not transition_result["valid"]:

                    issues = transition_result["errors"]

                    print("\nTransition validation failed.")
                    print(issues)

                else:

                    # Check narrative consistency
                    consistency_result = self.consistency_validator.validate_consistency(
                        story_plan,
                        self.memory_manager.get_memory(),
                        scene,
                        extracted_state
                    )

                    if consistency_result["consistent"]:

                        print("\nScene passed all validations!")

                        # Save validated scene and extracted changes
                        self.memory_updater.update_memory(
                            extracted_state,
                            scene,
                            scene_number
                        )

                        print(f"\nScene {scene_number} saved to memory.")
                        break

                    issues = consistency_result["issues"]

                    print("\nConsistency validation failed.")
                    print(issues)

                # Automatic correction attempts
                if automatic_retries < self.max_retries:

                    print("\nAttempting automatic scene correction...")

                    scene = self.revise_scene(
                        story_plan,
                        context,
                        scene,
                        issues
                    )

                    automatic_retries += 1
                    continue

                # Ask the user for feedback after automatic retries
                if not user_revision_used:

                    print("\nAutomatic correction attempts exhausted.")

                    feedback = input(
                        "\nPlease provide feedback to correct the scene: "
                    )

                    if not feedback.strip():

                        print("\nNo feedback provided. Scene rejected.")
                        story_stopped = True
                        break

                    scene = self.revise_scene(
                        story_plan,
                        context,
                        scene,
                        issues,
                        feedback
                    )

                    user_revision_used = True
                    continue

                # Stop if the final correction also fails
                print("\nScene could not pass validation. It was not saved.")

                story_stopped = True
                break

        print("\n===== STORY GENERATION FINISHED =====")
