from typing import TypeAlias, Dict, List

Json: TypeAlias = (
    Dict[str, "Json"] |
    List["Json"] |
    str |
    int |
    float |
    bool |
    None
)