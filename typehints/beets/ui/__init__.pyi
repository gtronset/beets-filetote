from collections.abc import Callable
from optparse import OptionParser, Values
from typing import Any

from beets.library import Library
from beets.util.pathformats import PathFormat

class Subcommand:
    name: str
    parser: OptionParser
    func: Callable[[Library, Values, list[str]], None]

# TODO(gtronset): Remove this once beets 2.11 and below are no longer supported.
# https://github.com/gtronset/beets-filetote/pull/302
def get_path_formats(subview: Any | None = None) -> list[PathFormat]: ...
