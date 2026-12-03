# Звіт до лабораторної роботи

## Тема: Автоматизація запуску тестів за допомогою GitHub Actions

### Мета роботи

Ознайомитися з GitHub Actions, навчитися створювати workflow для автоматичного запуску тестів Python-проєкту та перевіряти результати його виконання.

### Хід роботи

1. Створено окремий GitHub-репозиторій `github-actions-testing`.
2. Підготовлено Flask-проєкт, який містить файли `app.py`, `test_app.py` та `requirements.txt`.
3. Створено каталог `.github/workflows` та файл `python-app.yml`.
4. Налаштовано автоматизацію за допомогою GitHub Actions.
5. Додано кроки workflow:
   - Checkout repository — отримання коду репозиторію;
   - Set up Python — налаштування середовища Python;
   - Install dependencies — встановлення залежностей;
   - Run integration tests — запуск інтеграційних тестів.
6. Налаштовано запуск workflow після `push`, створення `pull_request` та вручну через `workflow_dispatch`.
7. Виконано відправлення проєкту на GitHub.
8. Перевірено успішність виконання workflow у вкладці Actions.
9. Додано Status Badge до файлу README.md.

### Результати тестування

Під час локального запуску команди `pytest -v` успішно пройшли всі 4 інтеграційні тести:

- `test_get_tasks_empty` — PASSED;
- `test_create_task` — PASSED;
- `test_create_task_invalid` — PASSED;
- `test_get_tasks_after_creation` — PASSED.

GitHub Actions також успішно виконав усі кроки workflow.

### Висновок

Під час виконання лабораторної роботи було освоєно основи автоматизації тестування за допомогою GitHub Actions. Створено workflow для автоматичного встановлення залежностей та запуску інтеграційних тестів Python-проєкту. Перевірено успішність виконання автоматизованого процесу та додано бейдж статусу до README.md.

### Скріншот успішного виконання GitHub Actions

![GitHub Actions Success](pictures/github-actions-success.png)
