import json
import shutil
from pathlib import Path

from src.validation.weather_validator import WeatherValidator
from src.utils.logger import get_logger


logger = get_logger()


class ValidationRunner:

    def __init__(self):

        self.validator = WeatherValidator()

        self.raw_path = Path("data/raw")

        self.validated_path = Path("data/validated")

        self.rejected_path = Path("data/rejected")

        self.report_path = Path("reports")

        self.validated_path.mkdir(exist_ok=True)

        self.rejected_path.mkdir(exist_ok=True)

        self.report_path.mkdir(exist_ok=True)

    def run(self):

        logger.info("Starting validation process...")

        json_files = sorted(self.raw_path.glob("*.json"))

        report = {
            "processed_files": 0,
            "valid_files": 0,
            "invalid_files": 0,
            "details": []
        }

        for file in json_files:

            try:

                with open(file, encoding="utf-8") as f:
                    data = json.load(f)

                valid, errors = self.validator.validate(data)

                report["processed_files"] += 1

                destination = (
                    self.validated_path
                    if valid
                    else self.rejected_path
                )

                shutil.copy2(file, destination / file.name)

                if valid:

                    report["valid_files"] += 1

                    logger.success(f"{file.name} -> VALID")

                else:

                    report["invalid_files"] += 1

                    logger.error(f"{file.name} -> INVALID")

                report["details"].append(
                    {
                        "file": file.name,
                        "valid": valid,
                        "errors": errors
                    }
                )

            except Exception as e:

                logger.exception(e)

        report_file = self.report_path / "validation_report.json"

        with open(report_file, "w", encoding="utf-8") as f:

            json.dump(
                report,
                f,
                indent=4,
                ensure_ascii=False
            )

        logger.success("Validation finished.")

        logger.info(f"Processed : {report['processed_files']}")

        logger.info(f"Valid     : {report['valid_files']}")

        logger.info(f"Invalid   : {report['invalid_files']}")

        logger.info(f"Report : {report_file}")


def main():

    ValidationRunner().run()


if __name__ == "__main__":
    main()