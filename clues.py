import json

def choose_clues(case_type) :
    with open('clues.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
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
    data = json.load(truth)

