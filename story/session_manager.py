import os
import json
import uuid
import re

from memory.memory_manager import MemoryManager


class StorySessionManager:

    def __init__(self):
        self.stories_folder = "data/stories"
        os.makedirs(self.stories_folder, exist_ok=True)

    def create_session(self, story_plan):

        story_id = f"story_{uuid.uuid4().hex[:8]}"

        memory_manager = MemoryManager(story_id)

        memory_manager.memory["story_plan"] = story_plan
        memory_manager.save_memory()

        return memory_manager

    def load_session(self, story_id):

        memory_file = os.path.join(
            self.stories_folder,
            f"{story_id}.json"
        )

        if not os.path.exists(memory_file):
            raise FileNotFoundError("Story session not found.")

        return MemoryManager(story_id)

    def list_sessions(self):

        stories = []

        for filename in os.listdir(self.stories_folder):

            if filename.endswith(".json"):

                story_id = filename[:-5]

                stories.append(story_id)

        return stories

    def get_session_info(self, story_id):

        memory_manager = self.load_session(story_id)
        memory = memory_manager.get_memory()

        story_plan = memory.get("story_plan", "")

        return {
            "story_id": story_id,
            "title": self.extract_story_title(story_plan),
            "scene_count": len(memory.get("scenes", []))
        }


    def extract_story_title(self, story_plan):

        lines = story_plan.splitlines()

        for index, line in enumerate(lines):

            line = line.strip().strip("*").strip()

            if line.startswith("#"):
                line = line.lstrip("#").strip()

            if line.lower() in ["title:", "story title:"]:

                for next_line in lines[index + 1:]:

                    next_line = next_line.strip().strip("*").strip()

                    if next_line:
                        return next_line.lstrip("#").strip()

            if line.lower().startswith("title:"):
                title = line.split(":", 1)[1].strip()

                if title:
                    return title.strip("*").strip()

            if line.lower().startswith("story title:"):
                title = line.split(":", 1)[1].strip()

                if title:
                    return title.strip("*").strip()

        return "Untitled Story"