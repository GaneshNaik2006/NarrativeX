
import os
import json
import copy
from datetime import datetime

from story.story_input import collect_story_input
from story.Story_Planner import StoryPlanner
from story.plan_review import review_plan
from story.session_manager import StorySessionManager
from agent.narrative_agent import NarrativeAgent


def edit_story_plan(memory_manager):

    memory = memory_manager.get_memory()

    old_plan = memory.get("story_plan", "")

    print("\n===== CURRENT STORY BLUEPRINT =====")
    print(old_plan)

    feedback = input(
        "\nWhat changes would you like to make to the entire story? "
    ).strip()

    if not feedback:
        print("\nNo changes requested.")
        return old_plan

    planner = StoryPlanner()

    print("\nGenerating revised story blueprint...")

    revised_plan = planner.revise_existing_plan(
        old_plan,
        feedback,
        memory
    )

    while True:

        print("\n===== REVISED STORY BLUEPRINT =====")
        print(revised_plan)

        print("\n1. Approve and restart story")
        print("2. Request further changes")
        print("3. Cancel editing")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":

            # Create archive directory
            archive_folder = os.path.join(
                "data",
                "stories",
                "archives"
            )

            os.makedirs(archive_folder, exist_ok=True)

            # Preserve previous story memory
            previous_memory = copy.deepcopy(memory)

            timestamp = datetime.now().strftime(
                "%Y%m%d_%H%M%S_%f"
            )

            archive_filename = (
                f"{memory_manager.story_id}_revision_{timestamp}.json"
            )

            archive_path = os.path.join(
                archive_folder,
                archive_filename
            )

            # Save previous story as an archive
            with open(
                archive_path,
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    previous_memory,
                    file,
                    indent=4
                )

            # Preserve blueprint revision history
            plan_history = memory.get("plan_history", [])

            plan_history.append({
                "version": len(plan_history) + 1,
                "previous_plan": old_plan,
                "new_plan": revised_plan,
                "feedback": feedback,
                "updated_at": datetime.now().isoformat(),
                "archive_file": archive_filename
            })

            # Initialize fresh active story memory
            new_memory = {
                "story_id": memory_manager.story_id,
                "story_plan": revised_plan,
                "plan_history": plan_history,
                "characters": [],
                "relationships": [],
                "events": [],
                "world_facts": [],
                "scenes": [],
                "scene_metadata": []
            }

            # Update active story memory
            memory_manager.memory = new_memory

            try:

                memory_manager.save_memory()

            except Exception:

                # Restore previous in-memory state if saving fails
                memory_manager.memory = previous_memory

                print("\nFailed to save revised story.")
                print("Previous story memory has been restored.")
                print("The archived backup has been preserved.")

                return old_plan

            print("\n===== STORY RESTARTED =====")
            print("\nNew blueprint approved.")
            print("Previous story archived successfully.")
            print("Old scenes and story state cleared.")
            print("Scene generation will start from Scene 1.")

            return revised_plan

        elif choice == "2":

            feedback = input(
                "\nWhat else would you like to change? "
            ).strip()

            if not feedback:
                print("\nPlease provide some feedback.")
                continue

            revised_plan = planner.revise_existing_plan(
                revised_plan,
                feedback,
                memory
            )

        elif choice == "3":

            print("\nBlueprint editing cancelled.")
            return old_plan

        else:

            print("\nInvalid choice.")


def create_new_story(session_manager):

    story_data = collect_story_input()

    planner = StoryPlanner()

    plan = planner.create_plan(story_data)

    while True:

        review_result = review_plan(plan)

        if review_result is None:
            print("\nPlease try again.")
            continue

        if review_result["approved"]:

            plan = review_result["plan"]
            break

        feedback = review_result["feedback"]

        print("\nRevising your story plan...")

        revised_plan = planner.revise_plan(
            plan,
            feedback
        )

        if revised_plan:
            plan = revised_plan
        else:
            print("\nRevision failed. Keeping previous plan.")

    memory_manager = session_manager.create_session(plan)

    print("\nNew story session created!")
    print("Story ID:", memory_manager.story_id)

    return memory_manager, plan


def load_existing_story(session_manager):

    saved_stories = session_manager.list_sessions()

    if not saved_stories:

        print("\nNo saved stories found.")
        return None, None

    print("\n===== SAVED STORIES =====")

    for index, story_id in enumerate(saved_stories, start=1):

        info = session_manager.get_session_info(story_id)

        print(f"\n{index}. {info['title']}")
        print(f"   Story ID: {info['story_id']}")
        print(f"   Scenes generated: {info['scene_count']}")

    try:

        selected = int(
            input("\nSelect a story: ")
        )

        if selected < 1 or selected > len(saved_stories):

            print("\nInvalid selection.")
            return None, None

    except ValueError:

        print("\nPlease enter a valid number.")
        return None, None

    story_id = saved_stories[selected - 1]

    memory_manager = session_manager.load_session(story_id)

    story_plan = memory_manager.get_memory().get("story_plan")

    if not story_plan:

        print("\nStory blueprint not found.")
        return None, None

    print("\nStory session loaded successfully!")
    print("Story ID:", story_id)

    return memory_manager, story_plan


def main():

    print("\n================================")
    print("       WELCOME TO NARRATIVEX")
    print("================================")

    session_manager = StorySessionManager()

    while True:

        print("\n===== MAIN MENU =====")
        print("1. Create a new story")
        print("2. Continue an existing story")
        print("3. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":

            memory_manager, story_plan = create_new_story(
                session_manager
            )

        elif choice == "2":

            memory_manager, story_plan = load_existing_story(
                session_manager
            )

            if memory_manager is None:
                continue

        elif choice == "3":

            print("\nThank you for using NarrativeX!")
            break

        else:

            print("\nInvalid choice.")
            continue

        # Story action menu

        while True:

            print("\n===== STORY ACTIONS =====")
            print("1. Generate scenes")
            print("2. Edit story blueprint")
            print("3. View current blueprint")
            print("4. Exit story")

            action = input("\nChoose an action: ").strip()

            if action == "1":

                try:

                    scene_count = int(
                        input(
                            "\nHow many scenes would you like to generate? "
                        )
                    )

                    if scene_count <= 0:

                        print("\nEnter a positive number.")
                        continue

                except ValueError:

                    print("\nPlease enter a valid number.")
                    continue

                agent = NarrativeAgent(memory_manager)

                agent.run_story(
                    story_plan,
                    scene_count=scene_count
                )

            elif action == "2":

                updated_plan = edit_story_plan(memory_manager)

                if updated_plan:
                    story_plan = updated_plan

            elif action == "3":

                print("\n===== CURRENT STORY BLUEPRINT =====")
                print(story_plan)

            elif action == "4":

                print("\nReturning to main menu.")
                break

            else:

                print("\nInvalid choice.")


if __name__ == "__main__":
    main()
