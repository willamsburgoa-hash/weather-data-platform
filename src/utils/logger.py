from loguru import logger
import sys


def get_logger():
    """
    return an instance of logger.
    """

    # Elimina la configuración por defecto para evitar logs duplicados
    logger.remove()

    # Mostrar logs en consola
    logger.add(
        sys.stdout,
        level="INFO",
        format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}",
    )

    return logger
