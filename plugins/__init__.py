import os
import importlib

def register(client):
    for filename in os.listdir(os.path.dirname(__file__)):
        if filename.endswith('.py') and filename != '__init__.py':
            module = importlib.import_module(f'plugins.{filename[:-3]}')
            if hasattr(module, 'register'):
                module.register(client)
