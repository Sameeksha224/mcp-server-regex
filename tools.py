import re
from pydantic import BaseModel
from typing import Optional


# ---------- Match Tool ----------
class MatchInput(BaseModel):
    pattern: str
    text: str
    flags: Optional[str] = ""


async def match_regex(args: MatchInput):
    regex = re.compile(args.pattern, _parse_flags(args.flags))
    matches = regex.findall(args.text)
    return {"matches": matches}


# ---------- Replace Tool ----------
class ReplaceInput(BaseModel):
    pattern: str
    text: str
    replacement: str
    flags: Optional[str] = ""


async def replace_regex(args: ReplaceInput):
    regex = re.compile(args.pattern, _parse_flags(args.flags))
    result = regex.sub(args.replacement, args.text)
    return {"result": result}


# ---------- Validate Tool ----------
class ValidateInput(BaseModel):
    pattern: str
    flags: Optional[str] = ""


async def validate_regex(args: ValidateInput):
    try:
        re.compile(args.pattern, _parse_flags(args.flags))
        return {"valid": True}
    except re.error as e:
        return {"valid": False, "error": str(e)}


def _parse_flags(flags: str) -> int:
    flag_map = {
        "i": re.IGNORECASE,
        "m": re.MULTILINE,
        "s": re.DOTALL,
    }
    value = 0
    for f in flags:
        value |= flag_map.get(f, 0)
    return value
