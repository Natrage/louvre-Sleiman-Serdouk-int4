import time
import utils
import clues


def _find_person(code):
    visitors = utils.load_file("visitors.json")
    for person in visitors:
        if person["code"] == code:
            return person
    employees = utils.load_file("employees.json")
    for person in employees:
        if person["code"] == code:
            return person
    return {}


def inspect_scene(detective, truth):
    print("\n--- Inspecting the Apollo Gallery ---")
    time.sleep(1)
    print("You examine the broken display cases and the floor carefully.")
    time.sleep(1)
    all_clues = clues.choose_clues(truth["case_type"])
    for code in all_clues:
        if code not in detective["found_clues"]:
            detective["found_clues"].append(code)
            detective["score"] = detective["score"] + 10
            utils.add_to_log("Found clue " + code + " during scene inspection.")
            print("New clue found:", code)
            break
    else:
        print("You did not find any new clue here.")


def interrogate(detective,code, context, truth):
    print("\n--- Interrogation Room ---")
    visitors = utils.load_file("visitors.json")
    employees = utils.load_file("employees.json")
    all_people = visitors + employees

    for i in range(len(all_people)):
        p = all_people[i]
        print(i + 1, "-", p["name"], "(", p["code"], ")")

    choice = input("Choose a person number to interrogate: ").strip()
    if not choice.isdigit():
        print("Invalid choice.")
        return
    index = int(choice) - 1
    if index < 0 or index >= len(all_people):
        print("Invalid choice.")
        return

    person = all_people[index]
    code = person["code"]
    print("\nYou interrogate", person["name"], "...")
    time.sleep(1)

    if code in context["interrogated"]:
        print("You already interrogated this person.")
        return

    context["interrogated"].append(code)
    utils.add_to_log("Interrogated " + person["name"] + " (" + code + ").")

    if code not in detective["identified_suspects"] and code[0] == "V":
        detective["identified_suspects"].append(code)

    if code == truth["main_culprit"]:
        print(person["name"], "seems very nervous and avoids your eyes.")
    elif code == truth["accomplice"]:
        print(person["name"], "contradicts the alarm log.")
    elif code == truth["innocent"]:
        print(person["name"], "looks confused and says someone framed them.")
    else:
        print(person["name"], "gives a calm and consistent testimony.")

    detective["score"] = detective["score"] + 5


def accuse(detective, truth):
    print("\n--- Final Accusation ---")
    case_type = truth["case_type"]
    if case_type == "fake_theft":
        confirm = input("Do you think this is a fake theft? (yes/no): ").strip().lower()
        if confirm == "yes":
            print("Congratulations! You solved the case: it was a fake theft.")
            detective["score"] = detective["score"] + 50
            return True
        else:
            print("Wrong accusation. It was actually a fake theft.")
            return False

    visitors = utils.load_file("visitors.json")
    for p in visitors:
        print(p["code"], "-", p["name"])

    guess = input("Enter the code of the main culprit: ").strip().upper()
    if guess == truth["main_culprit"]:
        print("Correct! You found the main culprit!")
        detective["score"] = detective["score"] + 50
        if case_type == "thief_with_accomplice":
            employees = utils.load_file("employees.json")
            for p in employees:
                print(p["code"], "-", p["name"])
            guess_acc = input("Enter the code of the accomplice: ").strip().upper()
            if guess_acc == truth["accomplice"]:
                print("Correct! You also found the accomplice!")
                detective["score"] = detective["score"] + 30
                return True
            else:
                print("Wrong accomplice. The accomplice was", truth["accomplice"])
                return False
        return True
    else:
        print("Wrong accusation. The main culprit was", truth["main_culprit"])
        return False


def generate_report(detective, truth):
    lines = []
    lines.append("   LOUVRE MYSTERY <------> FINAL REPORT  ")
    lines.append("Detective: " + detective["name"])
    lines.append("Final score: " + str(detective["score"]))
    lines.append("Case type: " + truth["case_type"])
    lines.append("Main culprit: " + truth["main_culprit"])
    lines.append("Accomplice: " + truth["accomplice"])
    lines.append("Innocent framed: " + truth["innocent"])
    lines.append("Clues found: " + ", ".join(detective["found_clues"]))
    content = "\n".join(lines)
    utils.replace_report(content)
    print("\nFinal report saved to data/final_report.txt.")

