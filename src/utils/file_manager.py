from pathlib import Path
from datetime import datetime
import json


class FileManager:
    """
    class in charge of handling program files.
    """

    def __init__(self, base_path: str = "data/raw"):
        self.base_path = Path(base_path)
        self.base_path.mkdir(parents=True, exist_ok=True)

    def save_json(self, city_name: str, data: dict) -> Path:
        """
        Save a JSON file in the RAW folder.

        Parameters
        ----------
        city_name : str
            Nombre de la ciudad.

        data : dict
            Respuesta de la API.

        Returns
        -------
        Path
            Path of the created file.
        """

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        filename = f"{city_name.lower().replace(' ', '_')}_{timestamp}.json"

        filepath = self.base_path / filename

        with open(filepath, "w", encoding="utf-8") as file:
            json.dump(
                data,
                file,
                ensure_ascii=False,
                indent=4
            )

        return filepath