from typing import Any, TypeAlias

from beets.util.functemplate import Template

# Beets 2.14+ returns string formats; older releases return compiled Templates.
PathFormat: TypeAlias = tuple[str, str | Template]

def get_path_formats(subview: Any) -> list[PathFormat]: ...
