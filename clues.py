import utils

def choose_clues(case_type) :
    data = utils.load_file('clues.json')
    clues = []
    if case_type == 'fake_theft' :
        clues.append(data['C01'])
        clues.append(data['C07'])
        clues.append(data['C09'])
        clues.append(data['C010'])

    elif case_type == 'frame_up' :
        clues.append(data['C08'])
    else :
        clues.append(data['C01'])
        clues.append(data['C02'])
        clues.append(data['C03'])
        clues.append(data['C04'])
        clues.append(data['C05'])
        clues.append(data['C06'])
        clues.append(data['C07'])
    return clues

def _targets(role, truth) :
    implicated = []
    cleared = []
    if role == 'alarm_bypass' or role == 'contradictory_testimony' :
        implicated.append(truth['accomplice'])
        if not truth['accomplice'] :
            implicated.append(truth['main_culprit'])
    elif role == 'glove_prints' or role == 'timeline_gap' :
        implicated.append(truth['main_culprit'])
    elif role == 'camera_footage' :
        implicated.append(truth['main_culprit'])
    elif role == 'frame_up' :
        implicated.append(truth['innocent'])
    elif role == 'solid_alibi' :
        temp = utils.load_file('visitors.json')
        for i in temp['code'] :
            if temp['code'][i] != truth['main_culprit'] and temp['code'][i] != truth['innocent'] :
                cleared.append(temp['code'][i])
    elif role == 'fake_theft' :
        temp = utils.load_file('visitors.json')
        for i in temp['code']:
            cleared.append(temp['code'][i])
    return implicated, cleared

def found_cards(detective, truth) :
    clues = []
    clue = utils.load_file('clues.json')
    for i in clue :
        if i['id'] in detective['found_clues'] :
            _, i['cleared'] = _targets(clue['role'][i], truth)
            i['implicated'], _ = _targets(clue['role'][i], truth)
            clues.append(i)
    return clues

def analyze(detective, truth) :
    datas = utils.load_file('clues.json')
    scores = truth['base_scores']
    for elt in scores :
        if elt in found_cards(detective, truth)['implicated'] :
            scores[elt] += 15
            if scores[elt] > 100 :
                scores[elt] = 100
        elif elt in found_cards(detective, truth)['cleared'] :
            scores[elt] -= 20
            if scores[elt] < 0  :
                scores[elt] = 0
        if scores[elt] >= 70 :
            detective['hypotheses'] = "You start to focus on",datas[elt],"as this visitor seems to be very suspicious"
        elif 45 <= scores[elt] < 70:
            detective['hypotheses'] = "Something about ",datas[elt],"feels off, you keep an eye on this visitor.."
        elif scores[elt] <= 10 :
            detective['hypotheses'] = "According to you, this visitor could never be the culprit. You continue your researches..."
    return scores

def display_cards(detective, truth) :
    cards = found_cards(detective, truth)
    for elt in cards :
        print(elt, end='')

def display_scores(detective, truth) :
    datas = utils.load_file('visitors.json')
    scores = analyze(detective, truth)
    mini = 0
    dicto = {}
    for elt in scores :
        if scores[elt] >= mini :
            for visitor in datas:
                if visitor['code'] == elt:
                    dicto[visitor['name']] = scores[elt]
    for names in dicto :
        print(names, ":", dict[names], "/100")

