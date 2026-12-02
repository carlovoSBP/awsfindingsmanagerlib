"""awsfindingsmanagerlib module."""

import logging

LOGGER = logging.getLogger("awsfindingsmanagerlib")
LOGGER.addHandler(logging.NullHandler())


def hello(someone: str = "you") -> str:
    """Greet someone.

    Args:
        someone: The name of the person to greet.

    Returns:
        A greeting message.
    """
    return f"Hello {someone} from awsfindingsmanagerlib!"
