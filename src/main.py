import requests

from src.api_client import create_task
from src.excel_reader import read_tasks
from src.validator import validate_task


def main():

    tasks = read_tasks()

    # orient="records" transforma cada linha do DataFrame em um dict
    records = tasks.to_dict(orient="records")

    valid_tasks = []
    invalid_tasks = []
    created_tasks = []
    failed_tasks = []

    # tabela contém cabeçalhos (start=2)
    for index, record in enumerate(records, start=2):
        try:
            validated_task = validate_task(record)
            valid_tasks.append({"row": index, "task": validated_task})

        except (TypeError, ValueError) as error:
            invalid_tasks.append(
                {
                    "row": index,
                    "task": record,
                    "error": str(error),
                }
            )

    for item in valid_tasks:
        row = item["row"]
        task = item["task"]

        try:
            created_task = create_task(**task)
            created_tasks.append({"row": row, "response": created_task})

        except requests.exceptions.Timeout as error:
            failed_tasks.append({"row": row, "error": str(error)})

        except requests.exceptions.ConnectionError as error:
            failed_tasks.append({"row": row, "error": str(error)})

        except requests.exceptions.HTTPError as error:
            failed_tasks.append({"row": row, "error": str(error)})

    print(f"Tarefas criadas: {len(created_tasks)}")
    print(f"Falhas na API: {len(failed_tasks)}")


if __name__ == "__main__":
    main()
