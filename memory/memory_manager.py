import json
import os

class MemoryManager:
    def __init__(self,story_id):
        self.story_id=story_id
        self.memory_folder="data/stories"
        os.makedirs(self.memory_folder,exist_ok=True)
        self.memory_file=os.path.join(
            self.memory_folder,
            f"{self.story_id}.json"
        )
        if os.path.exists(self.memory_file):
            self.memory=self.load_memory()

        else:
            self.memory={
                "story_id":self.story_id,
                "characters":[],
                "relationships":[],
                "events":[],
                "world_facts":[],
                "scenes":[],
                "scene_metadata": []

            }

            self.save_memory()
        if "scene_metadata" not in self.memory:
            self.memory["scene_metadata"] = []
            self.save_memory()

    def save_memory(self):

        with open(self.memory_file,"w",encoding="utf-8") as file:
            json.dump(self.memory,file,indent=4)

    def load_memory(self):
        with open(self.memory_file, "r", encoding="utf-8") as file:
            return json.load(file)

    def get_memory(self):

        return self.memory

    def add_character(self,character):
        self.memory["characters"].append(character)
        self.save_memory()

    def add_relationship(self,relationship):
        self.memory["relationships"].append(relationship)
        self.save_memory()

    def add_event(self,event):
        self.memory["events"].append(event)
        self.save_memory()

    def add_world_fact(self,fact):
        self.memory["world_facts"].append(fact)
        self.save_memory()


    def update_character(self, character_name, updates):

        for character in self.memory["characters"]:

            if character["name"] == character_name:

                character.update(updates)

                self.save_memory()

                return True

        return False


    def find_character(self, character_name):

        for character in self.memory["characters"]:

            if character["name"] == character_name:

                return character

        return None

