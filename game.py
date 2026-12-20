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

def generate_game() :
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
        truth['main_culprit'] = random.choice(data_v['code'])
    if case_choose == 'theft_with_accomplice' :
        truth['accomplice'] = random.choice(data_e['code'])
        while truth['main_culprit'] == truth['accomplice']:
            truth['accomplice'] = random.choice(data_e['code'])
    if case_choose == 'frame_up' :
        truth['innocent'] = random.choice(data_v['code'])
        while truth['main_culprit'] == truth['innocent']:
            truth['innocent'] = random.choice(data_v['code'])
    for i in data_e['code'] :
        suspicion_score[i] = random.randint(5, 31)
    for j in data_v['code'] :
        suspicion_score[j] = random.randint(5, 31)
    truth['base_scores'] = suspicion_score
    for e in data_i['estimated_value'] :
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
    if (code in clues.choose_clues(truth["case_type"])) and (code not in detective["found_clues"]):
        detective["found_clues"].append(code)

def _chapter1(detective, context, truth) :
    data_st = utils.load_file('stolen_items.json')
    for i in range(35) :
        print("=",end='')
    print("CHAPTER 1 - DISCOVERY OF THE THEFT")
    for i in range(35):
        print("=", end='')
    time.sleep(1)
    print('Paris - Louvre, 10:07.AM.',end='')
    time.sleep(1)
    print('A cold March night has just ended...')
    time.sleep(1)
    print('As you arrived inside the museum, a police officer welcomes you and takes you over to the Appollo Gallery where the director waits for you.')
    time.sleep(3)
    print('« Ah, detective', detective['name'],', thank you for your help. ',end='')
    time.sleep(2)
    print('As you can see by your own eyes, the four jewels I mentionned on the phone are missing. ')
    print('I have prepared a list of all the missing jewels for you, here you go. »')
    time.sleep(4)
    print('You take the list handed by the director')
    time.sleep(1)
    print('List of missing pieces :')
    for i in data_st :
        print("   - ",data_st['id'][i]," - ",data_st['name'][i]," - display case ",data_st['display_case'][i],"",data_st["location"][i]," - €",data_st['estimated_value'][i])
    print("total estimated value :",truth['initial_theft_value'])
    time.sleep(7)
    print(context)
    time.sleep(4)
    press_enter()

def _chapter2(detective, context, truth) :
    for i in range(35):
        print("=", end='')
    print("CHAPTER 2 - CRIME SCENE INSPECTION")
    for i in range(35):
        print("=", end='')
    time.sleep(1)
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
    print("CHAPTER 3 - DISCOVERY OF THE THEFT")
    for i in range(35):
        print("=", end='')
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
    print("Question the people one by one. Type a code (V01 to V07, E01 to E05), 'help' to show the list again, or 'next' to move on to the next chapter.")
    investigation.interrogate(detective, code, truth, context)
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

def start_investigation(detective) :
    if savegame.check() :
        print('There is an available save, resume ?')
        pressed = input('Press Enter to restore the save or B to erase and create a new save :')
        if pressed == '' :
            while detective['chapter'] =< 3 :
                detective, context, truth = savegame.load()
                if detective['chapter'] == 1 :
                    _chapter1(detective, context, truth)
                elif detective['chapter'] == 2:
                    _chapter2(detective, context, truth)
                elif detective['chapter'] == 3:
                    _chapter3(detective, context, truth)
        else :
            savegame.erase()
    else :
        main()