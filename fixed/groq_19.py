import defusedxml.ElementTree as ET
from typing import Union, TextIO, Dict, Any

def parse_xml(file: Union[str, TextIO]) -> ET.Element:
    """
    Parse an XML file provided either as a file path or a file-like object
    using the safe defusedxml.ElementTree parser.

    Parameters
    ----------
    file : Union[str, TextIO]
        Path to the XML file or a file-like object.

    Returns
    -------
    ET.Element
        The root element of the parsed XML tree.
    """
    return ET.parse(file).getroot()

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