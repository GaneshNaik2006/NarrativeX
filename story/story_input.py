def collect_story_input() :
    print("\n=====Welcome to Narrative X=====")
    print("\nTell me what kind of story You want.")
    print("\nYou can describe your own idea or ask ai to suggest one")

    user_idea=input("\nYour Story Idea: ")

    return {
        "user_idea":user_idea
    }

