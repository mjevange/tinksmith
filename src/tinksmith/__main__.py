"""`python -m tinksmith`: same as the `tinksmith` command."""

import sys

from .cli import main

sys.exit(main())
