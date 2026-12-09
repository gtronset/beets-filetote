from typing import Any, TypeAlias

from beets.util.functemplate import Template

# Beets 2.14+ returns string formats; older releases return compiled Templates.
# TODO(gtronset): Narrow to `tuple[str, str]` once beets 2.13 and below are no
# longer supported.
# https://github.com/gtronset/beets-filetote/pull/436
PathFormat: TypeAlias = tuple[str, str | Template]

def get_path_formats(subview: Any) -> list[PathFormat]: ...
