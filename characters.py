from utils import load_file


def _read_characters(file_name):
    data = load_file(file_name)
    L = []
    for person in data:
        info = (person["code"], person["name"], person["role"])
        L.append(info)
    return tuple(L)

VISITORS = _read_characters("visitors.json")
EMPLOYEES = _read_characters("employees.json")

