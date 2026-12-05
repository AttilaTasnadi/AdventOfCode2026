from pathlib import Path


def read_input(script_file: str, input_type: str = "ex") -> str:
    if input_type not in {"ex", "ff"}:
        raise ValueError("input_type must be 'ex' or 'ff'")

    input_path = Path(script_file).resolve().with_name(f"{input_type}.txt")
    return input_path.read_text(encoding="utf-8")