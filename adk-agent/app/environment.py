# ruff: noqa: RUF001
"""Середовище агента: перевірені відомості про техніки тест-дизайну.

Детермінований код без LLM.
Джерела фактів:
- ISTQB Certified Tester Foundation Level (CTFL) Syllabus v4.0 (2023);
- ISO/IEC/IEEE 29119-4:2021 Software testing — Test techniques;
- Lee Copeland, "A Practitioner's Guide to Software Test Design" (Artech House, 2004).
"""

TEST_TECHNIQUES: dict[str, str] = {
    "equivalence-partitioning": (
        "Класи еквівалентності (Equivalence Partitioning): техніка чорної скриньки, "
        "яка розбиває область вхідних або вихідних даних на валідні та невалідні групи, "
        "що мають оброблятися системою однаково. Для покриття кожного класу достатньо "
        "обрати одне представницьке значення, що зменшує загальну кількість тест-кейсів."
    ),
    "boundary-value-analysis": (
        "Аналіз граничних значень (Boundary Value Analysis): техніка чорної скриньки, "
        "яка розширює класи еквівалентності перевіркою значень на межах упорядкованих "
        "діапазонів. Базується на спостереженні, що дефекти найчастіше виникають саме "
        "на краях класів (мінімум, максимум та сусідні з ними значення)."
    ),
    "decision-table": (
        "Таблиці рішень (Decision Table Testing): техніка чорної скриньки для тестування "
        "складної бізнес-логіки, де результат залежить від комбінацій різних умов. "
        "Таблиця систематично відображає комбінації вхідних умов та відповідні дії "
        "системи, допомагаючи виявити суперечності й пропущені правила."
    ),
    "state-transition": (
        "Тестування переходів станів (State Transition Testing): техніка чорної скриньки "
        "для систем, поведінка яких залежить від поточного стану та попередніх подій. "
        "Перевіряє коректні й некоректні переходи між станами у відповідь на тригери "
        "за допомогою діаграми або таблиці станів."
    ),
    "pairwise-testing": (
        "Попарне тестування (Pairwise / All-Pairs Testing): комбінаторна техніка, яка "
        "формує мінімальний набір тестів так, щоб кожна можлива пара значень будь-яких "
        "двох вхідних параметрів була перевірена хоча б один раз. Ефективно скорочує "
        "комбінаторний вибух при великій кількості параметрів конфігурації."
    ),
    "use-case-testing": (
        "Тестування за сценаріями використання (Use Case Testing): техніка чорної скриньки, "
        "яка проєктує тести на основі взаємодії акторів із системою для досягнення "
        "бізнес-цілі. Охоплює основний потік виконання, альтернативні гілки та обробку "
        "виняткових ситуацій на рівні системного чи приймального тестування."
    ),
}

NOT_FOUND = "NOT_FOUND"


def normalize_name(name: str) -> str:
    """Зводить 'Decision Table', 'decision_table', ' DECISION-TABLE ' до 'decision-table'."""
    return name.strip().lower().replace(" ", "-").replace("_", "-")


def lookup_test_technique(name: str) -> str:
    """Return verified information about one software test design technique.

    Use it when the user asks about a specific test design technique such as
    equivalence-partitioning, boundary-value-analysis, decision-table,
    state-transition, pairwise-testing, or use-case-testing.

    Args:
        name: lowercase Latin identifier of the technique, for example
            "equivalence-partitioning" or "decision-table".

    Returns:
        "<id>: <description>" or a line starting with NOT_FOUND.
    """
    key = normalize_name(name)
    if key not in TEST_TECHNIQUES:
        return f"{NOT_FOUND}: no verified information about '{name}'."
    return f"{key}: {TEST_TECHNIQUES[key]}"


def list_test_techniques() -> str:
    """Return identifiers of all test design techniques known to the environment."""
    return ", ".join(sorted(TEST_TECHNIQUES))
