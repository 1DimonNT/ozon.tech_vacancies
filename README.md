# Ozon Tech Vacancies

## О проекте

Автотесты для вакансии Ozon Tech

## Технологии
- Python 3.12
- Pytest
- Allure Report
- Selenium / Selenoid
- Requests
- Jenkins
- Telegram

## Тесты (8 тестов)

### API Тесты (7)
| Тест | Описание |
|------|----------|
| test_get_posts | Получение списка постов |
| test_get_post_by_id | Получение поста по ID |
| test_get_comments | Получение комментариев |
| test_get_user | Получение пользователя |
| test_create_post | Создание поста |
| test_update_post | Обновление поста |
| test_delete_post | Удаление поста |

### UI Тесты (1)
| Тест | Описание |
|------|----------|
| test_registration_form | Регистрация на DemoQA |

## Установка
```bash
git clone https://github.com/1DimonNT/ozon.tech_vacancies.git
cd ozon.tech_vacancies
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Запуск
```bash
pytest tests/ -v --alluredir=allure-results
allure serve allure-results
```

## Jenkins
https://jenkins.autotests.cloud/job/ozon.tech_vacancies/
