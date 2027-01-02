# 03. Накопительная база знаний

Состав: events.jsonl, technologies.csv, regulations.csv, projects.csv, risks.csv, recommendations.csv, sources.csv, changes.jsonl. UTF-8; CSV с запятой и заголовком; даты ISO 8601; массивы в CSV — JSON-массивы в поле; пустое значение не равно нулю. ID уникальны, стабильны и не переиспользуются. Новые записи добавляются; изменения — только с записью в changes.jsonl. Удаление запрещено: применять WITHDRAWN/RETRACTED с причиной.

ID: EVT-YYYYMMDD-NNNN; TEC-NNNNN; REG-NNNNN; PRJ-NNNNN; RSK-NNNNN; REC-NNNNN; SRC-NNNNN; CHG-YYYYMMDD-NNNN. Нумерацию проверять на коллизии.

Novelty_Status: NEW, UPDATE, REPEAT, CORRECTION, WITHDRAWN. REPEAT — нет новых фактов, новый EVT не создаётся. UPDATE — новое существенное развитие с Related_Event_ID. CORRECTION — исправление с сохранением старого значения. Достоверность: HIGH/MEDIUM/LOW/UNVERIFIED. JSONL — один валидный JSON-объект на строку.

## Инициализация

Структура базы знаний и стартовые реестры созданы 2027-01-02. Bootstrap commit: `dd7f5f34a069479f97ecb0325ac37d6219963a43`. Стартовые реестры оставлены без искусственных записей; наполнение выполняется только после проверки источников.
