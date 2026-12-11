from src.validator import validate_task

record = {
    "Título": "   Revisar relatório   ",
    "Descrição": " Conferir informações ",
    "Prioridade": " high ",
}

validated_task = validate_task(record)

print(validated_task)
