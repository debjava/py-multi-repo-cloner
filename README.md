## multiple-repo-clone-python-1
Initial Python code to clone multiple repositories.

Important Notes:
This __init__.py is different from a normal one because it's explicitly controlling imports and exports.

Normal __init__.py (empty)
python
# Just makes the directory a Python package
# Nothing else happens automatically
Your __init__.py (explicit imports)
python
from . import git_cloner
__all__ = ['git_cloner']
What each part does
from . import git_cloner

. means "current package" (the cloner directory)
Imports git_cloner.py module into the package namespace
Makes git_cloner available when someone imports cloner
__all__ = ['git_cloner']

Controls what gets imported with from cloner import *
Defines the public API of your package
Hides internal modules from wildcard imports
The difference in practice
Without this __init__.py:

python
# This would work
from cloner import git_cloner
git_cloner.clone_all_repos()

# But this wouldn't work (git_cloner wouldn't be available)
from cloner import *
With this __init__.py:

python
# Both work
from cloner import git_cloner
from cloner import *  # git_cloner is now available

# You can also do this
import cloner
cloner.git_cloner.clone_all_repos()
Why this matters
Cleaner imports - Users don't need to know internal structure
API control - You decide what's public vs private
Convenience - from cloner import * works predictably
Namespace management - Brings git_cloner to the package level
This pattern is common when you want your package to feel like a single module rather than a collection of separate files.

---------------------------------
Notes:

pip install -e . installs your Python project in editable mode. Here's what it does:

What it means
pip install - Standard Python package installer
-e flag - "editable" mode (also called "development mode")
. - Install the current directory (where pyproject.toml is located)
Key Benefits
1. Live Code Changes

Changes to your source code are immediately reflected
No need to reinstall after modifying files
Perfect for development and testing
2. Package Structure Setup

Makes your local packages importable
Adds your project to Python's path
Allows imports like from cloner import git_cloner
What actually happens
Reads your pyproject.toml file
Creates a link (not a copy) to your source code
Installs dependencies listed in the file
Makes the package available system-wide
Regular vs Editable Install
Regular install (pip install .):

Copies files to site-packages
Changes require reinstallation
Editable install (pip install -e .):

--------------------------------------------------------

Command to create exe file

`pip install -e .`

`python -m PyInstaller --onefile run.py

with icon

`python -m PyInstaller --onefile run.py --icon image/cloner2.ico`

## Motivation
To be updated Later

## Build status
To be updated later

## Screenshots
To be updated later

## Technology Stack
To be updated later

## Features
To be updated later

## Installation
To be updated later

## How to use?
To be updated later

## License
A free and open source project.
MIT ©