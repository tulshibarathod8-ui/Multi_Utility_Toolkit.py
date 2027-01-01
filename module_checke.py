import importlib

def check_module(name):
    try:
        mod = importlib.import_module(name)
        return dir(mod)
    except ModuleNotFoundError:
        return None