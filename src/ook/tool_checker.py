def is_audible_cli_installed():
    """
    Check if the Audible CLI is installed on the system.

    Returns:
        bool: True if Audible CLI is installed, False otherwise.
    """
    import shutil

    return shutil.which("audible") is not None