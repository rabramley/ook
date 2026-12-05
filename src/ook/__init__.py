from ook.tool_checker import is_audible_cli_installed


def main() -> None:
    if not is_audible_cli_installed():
        raise RuntimeError("Audible CLI is not installed. Please install it to use this tool.")
        
    print("Hello from ook!")
