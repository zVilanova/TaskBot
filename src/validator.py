import pandas as pd


def validate_title(title):
    if not isinstance(title, str):
        raise TypeError("O título deve ser uma string.")
    
    title = title.strip()

    if not title:
        raise ValueError("O título não pode estar vazio.")

    if len(title) > 100:
        raise ValueError("O título não pode ultrapassar 100 caracteres.")

    return title


def validate_description(description):
    if pd.isna(description):
        return None

    if description is not None and not isinstance(description, str):
        raise TypeError("A descrição deve ser uma string ou None.")

    description = description.strip()

    return description if description else None


def validate_priority(priority):
    if not isinstance(priority, str):
        raise TypeError("A prioridade deve ser uma string.")

    priority = priority.strip().capitalize()

    priority_map = {"Low": 0, "Medium": 1, "High": 2}

    if priority not in priority_map:
        raise ValueError(f"Prioridade inválida: {priority}.")

    return priority


def validate_task(task):
    title = validate_title(task["Título"])
    description = validate_description(task["Descrição"])
    priority = validate_priority(task["Prioridade"])

    return {
        "title": title,
        "description": description,
        "priority": priority
    }