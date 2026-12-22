
def review_plan(plan):
    print("=====Blue Print=====")
    print(plan)

    print("\n======Review Your Plan======")
    print("1.Approve your Plan")
    print("2.Request Changes")

    choice=input("\n Enter your Choice: ")

    if choice=="1":
        return {
            "approved":True,
            "plan":plan
        }
    elif choice=="2":
        feedback=input("what changes do you need:")

        return {
            "approved":False,
            "plan":plan,
            "feedback":feedback
        }
    else :
        print("Invalid Choice")
        return None
