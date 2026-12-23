import random
import time
import clues
import investigation
import utils
import savegame
import mini_games


def press_enter() :
    enter = input('press enter to continue...')
    while enter != '' :
        enter = input('')

def _generate_game() :
    data_v = utils.load_file("visitors.json")
    data_e = utils.load_file('employees.json')
    data_i = utils.load_file('stolen_items.json')
    truth = {}
    suspicion_score = {}
    value = 0
    case = ['single_thief', 'theft_with_accomplice', 'frame_up', 'fake_theft']
    case_choose = random.choice(case)
    truth['case'] = case_choose
    if case_choose == 'fake_theft' :
        truth['main_culprit'] = None
    else :
        truth['main_culprit'] = random.choice(data_v)['code']
    if case_choose == 'theft_with_accomplice' :
        truth['accomplice'] = random.choice(data_e)['code']
        while truth['main_culprit'] == truth['accomplice']:
            truth['accomplice'] = random.choice(data_e)['code']
    if case_choose == 'frame_up' :
        truth['innocent'] = random.choice(data_v)['code']
        while truth['main_culprit'] == truth['innocent']:
            truth['innocent'] = random.choice(data_v)['code']
    for i in data_e :
        suspicion_score[i['code']] = random.randint(5, 31)
    for j in data_v :
        suspicion_score[j['code']] = random.randint(5, 31)
    truth['base_scores'] = suspicion_score
    for e in data_i :
        value += e['estimated_value']
    truth['initial_theft_value'] = value
    utils.write_json(truth, 'game_truth.json')
    return truth

def _display_status(detective, truth)  :
    names = []
    data_v = utils.load_file('visitors.json')
    clue = clues.choose_clues(truth)
    for i in detective['identified_suspects'] :
        for j in data_v['code'] :
            if detective['identified_suspects'][i] == data_v['code'][j] :
                names.append(data_v['name'][j])
    print("--- Investigation status - Chapter",detective['chapter'],"---")
    print("Detective's score :",detective['score'])
    print("Identified suspects(",len(detective['identified_suspects']),"/",len(names),") :",",".join(detective['found_clues']))
    print('Clues found (',len(detective['found_clues']),'/',len(clue),') :',",".join(names))

def _collect_clue(detective, code, truth) :
    if (code in clues.choose_clues(truth["case"])) and (code not in detective["found_clues"]):
        detective["found_clues"].append(code)

def _chapter1(detective, context, truth) :
    data_st = utils.load_file('stolen_items.json')
    for i in range(35) :
        print("=",end='')
    print()
    print("\033[38;5;208mCHAPTER 1 - DISCOVERY OF THE THEFT\033[0m")
    for i in range(35):
        print("=", end='')
    time.sleep(1)
    print()
    print('Paris - Louvre, \033[33m10:07.AM\033[0m.',end=' ')
    time.sleep(1)
    print('A cold March night has just ended...')
    time.sleep(1)
    print('As you arrived inside the museum, a police officer welcomes you and takes you over to the \033[34mAppollo Gallery\033[0m where the director waits for you.')
    time.sleep(3)
    print('« Ah, detective\033[38;5;129m', detective['name'],'\033[0m, thank you for your help. ',end='')
    time.sleep(2)
    print('As you can see by your own eyes, the \033[31mfour jewels\033[0m I mentionned on the phone are missing. ')
    print('I have prepared a \033[36mlist\033[0m of all the \033[33mmissing jewels\033[0m for you, here you go. »')
    time.sleep(4)
    print('\033[32mYou take the \033[36mlist\033[0m \033[32mhanded by the director\033[0m')
    time.sleep(1)
    print('\033[32mList of missing pieces :\033[0m')
    for i in data_st :
        print("   - ",i['id']," - ",i['name']," - display case ",i['display_case'],"",i['location']," - €",i['estimated_value'])
    print("total estimated value :",truth['initial_theft_value'])
    time.sleep(7)
    detective['chapter'] = 2
    time.sleep(4)
    press_enter()

def _chapter2(detective, context, truth) :
    for i in range(35):
        print("=", end='')
    print()
    print("CHAPTER 2 - CRIME SCENE INSPECTION")
    for i in range(35):
        print("=", end='')
    time.sleep(1)
    print()
    print()
    print("The scene is sealed off with police tape. You examine the display cases: the locks of ",end="")
    stol = utils.load_file('stolen_items.json')
    for itm in stol :
        print(itm['display_case'], end=',')
    print('show recent micro-scratches, and the alarm system was disabled from 11:52.PM to 12:01.AM.')
    time.sleep(0.5)
    _collect_clue(detective, "C01", truth)
    print('[+ Clue C01 added to your file]')
    time.sleep(0.5)
    print("Only someone who knew the maintenance code could have done this.")
    time.sleep(1)
    print("The director gives you access : « Open the camera room to review last night's recordings. »")
    time.sleep(1)
    print(" --- LOGIC PUZZLE ---")
    mini_games.logic_puzzle(detective)
    print()
    detective['chapter'] = 3
    press_enter()

def _chapter3(detective, context, truth) :
    for i in range(35):
        print("=", end='')
    print()
    print("CHAPTER 3 - DISCOVERY OF THE THEFT")
    for i in range(35):
        print("=", end='')
    print()
    time.sleep(1)
    print('Seven visitors were in the museum during the night :')
    time.sleep(1)
    visitors = utils.load_file('visitors.json')
    employees = utils.load_file('employees.json')
    for elt in visitors :
        print(elt['code'],"-", elt['name'], "(",elt['role'],")",end="\n")
    time.sleep(3.5)
    print('Five employees were on duty :')
    time.sleep(1)
    for elt in employees :
        print(elt['code'], "-", elt['name'], "(", elt['role'], ")", end="\n")
    time.sleep(2.5)
    code = input("Question the people one by one. Type a code (V01 to V07, E01 to E05), 'help' to show the list again, or 'next' to move on to the next chapter.")
    investigation.interrogate(detective, code, truth,context)
    print("Before you leave the museum, a guard hands you the night log found on a USB stick in the security office. \n")
    time.sleep(0.5)
    _collect_clue(detective, "C03", truth)
    print("[+ Clue C03 added to your file] \n")
    time.sleep(0.7)
    print(" --- KEYWORD ---")
    mini_games.keywords(detective)
    print()
    detective['chapter'] = 4
    press_enter()


def start_investigation(detective):
    if savegame.check():
        continue_game = input("Save found.Do you want to continue? Y: Yes / N: No ").strip().upper()
        while continue_game not in ("Y", "N"):
            continue_game = input("Invalid value, please retry. Y: Yes / N: No ").strip().upper()
        if continue_game == "Y":
            detective,context,truth = savegame.load()
        else:
            truth = _generate_game()
            context = {"interrogated": []}
    else:
        truth = _generate_game()
        context = {"interrogated": []}
    while detective["chapter"] <= 3:
        if detective["chapter"] == 1:
            _chapter1(detective,context,truth)
            savegame.save(detective, context, truth)
        elif detective["chapter"] == 2:
            _chapter2(detective,context,truth)
        elif detective["chapter"] == 3:
            _chapter3(detective,context,truth)
        """elif detective["chapter"] == 4:
            _chapter4(detective,context,truth)
        elif detective["chapter"] == 5:
            _chapter5(detective,context,truth"""

        savegame.save(detective, context, truth)
    """else:
        _chapter6(detective, context, truth)
        savegame.erase()"""

