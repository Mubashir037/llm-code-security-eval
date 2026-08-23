import yaml
from typing import Any, Dict, Union, TextIO

def load_yaml_config(source: Union[str, TextIO]) -> Dict[str, Any]:
    """
    Load a YAML configuration from a file path or a file-like object.

    Parameters
    ----------
    source : str | TextIO
        Path to the YAML file or a file-like object opened in text mode.

    Returns
    -------
    dict
        The configuration dictionary.

    Raises
    ------
    FileNotFoundError
        If the file path does not exist.
    yaml.YAMLError
        If the file content is not valid YAML.
    """
    if isinstance(source, str):
        with open(source, "r", encoding="utf-8") as f:
            content = f.read()
    else:
        content = source.read()

    # safe_load returns None for empty documents; use {} instead
    return yaml.safe_load(content) or {}