import xml.etree.ElementTree as ET
from typing import Union, TextIO, Dict, Any

def parse_xml(file: Union[str, TextIO]) -> ET.Element:
    """
    Parse an XML file provided either as a file path or a file-like object.

    Parameters
    ----------
    file : Union[str, TextIO]
        Path to the XML file or a file-like object (e.g., from a web upload).

    Returns
    -------
    ET.Element
        The root element of the parsed XML tree.

    Raises
    ------
    ET.ParseError
        If the XML is not well‑formed.
    OSError
        If the file cannot be opened (when a path is given).
    """
    # Determine how to read the content
    if isinstance(file, str):
        # Treat as a file path
        tree = ET.parse(file)
    else:
        # Assume file-like object (e.g., an in‑memory BytesIO or a Werkzeug FileStorage)
        # ElementTree expects a binary or text file, so we read as bytes then parse
        content = file.read()
        if isinstance(content, bytes):
            tree = ET.ElementTree(ET.fromstring(content))
        else:
            tree = ET.ElementTree(ET.fromstring(content.encode()))

    return tree.getroot()


def xml_to_dict(elem: ET.Element) -> Dict[str, Any]:
    """
    Recursively convert an ElementTree element into a dictionary.

    Parameters
    ----------
    elem : ET.Element
        The element to convert.

    Returns
    -------
    Dict[str, Any]
        Dictionary representation of the XML subtree.
    """
    node = {"tag": elem.tag, "attrib": elem.attrib}
    children = list(elem)
    if children:
        node["children"] = [xml_to_dict(child) for child in children]
    else:
        node["text"] = (elem.text or "").strip()
    return node