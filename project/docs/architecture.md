# Архитектура CampusFix

Модульный монолит Django. Один процесс и общая SQLite упрощают локальный запуск и атомарную запись. Границы ответственности проходят по приложениям.

- accounts — пользователь Django, признак сотрудника is_staff и ограничение демовхода.
- campus — инвентарь, помещения, данные для модели и SVG-плана.
- issues — формы и заявки. services.py отвечает за дубли, подтверждения, переходы и историю.
- dashboard — выборки, статистика и фильтры.

В MVT модель описывает данные, представление Python обрабатывает HTTP и вызывает сервис, шаблон строит HTML. JavaScript обновляет списки и запрашивает фрагмент по GET /check/. При POST /new/ сервер заново проверяет соответствие полей. Оборудование однозначно определяет комнату и категорию. Частичный уникальный индекс по оборудованию и неисправности действует для NEW и IN_PROGRESS. В SQLite транзакция IMMEDIATE резервирует запись до чтения. Автор и его подтверждение сохраняются атомарно. При конфликте уникальности сервис после отката вложенной транзакции ищет активную заявку. Число сообщивших равно числу уникальных пар заявка–пользователь.

## C4 · Контекст
```mermaid
flowchart LR
 S[Студент] -->|Сообщает, подтверждает и отслеживает| C[CampusFix]
 T[Технический сотрудник] -->|Обрабатывает очередь и фиксирует ремонт| C
```

## C4 · Контейнеры
```mermaid
flowchart LR
 U[Пользователь] --> B[Браузер · HTML, JS, SVG, WebGL]
 B -->|HTTP, cookie, CSRF| D[Django · MVT и сервисы]
 D -->|HTML и локальные ресурсы| B
 D -->|ORM| DB[(SQLite)]
```

## ER · Основные связи
```mermaid
erDiagram
 Building ||--o{ Floor : contains
 Floor ||--o{ Room : contains
 Room ||--o{ Equipment : contains
 Category ||--o{ Equipment : classifies
 Equipment }o--o{ ProblemType : allows
 Equipment ||--o{ Issue : concerns
 ProblemType ||--o{ Issue : describes
 User ||--o{ Issue : authors
 User o|--o{ Issue : resolves
 Issue ||--|{ IssueConfirmation : collects
 User ||--o{ IssueConfirmation : submits
 Issue ||--|{ IssueStatusHistory : records
 User ||--o{ IssueStatusHistory : changes
```

## Модель и ограничения

[Первая страница PDF AzTU](https://www.aztu.edu.az/web_admin/upload/files/aztu.edu.az/menus/4-2024/campus.pdf#page=1) использована для пропорций фасада, колоннады, лестниц и цоколя. Размеры приблизительные, тыльная часть, территория и план условны. Three.js создаёт группы этажей и InstancedMesh. OrbitControls управляет ортографической камерой, Raycaster определяет этаж. WebGL рисует при изменениях. При ошибке загрузки или потере контекста доступен SVG. Кнопка этажа работает и без JavaScript, для выбора комнат нужен JS.

Django даёт формы, сессии, CSRF и миграции. SQLite не требует службы, но сериализует записи. Поиск по Unicode выполняется на стороне Python для небольшой выборки. Перед масштабированием потребуются серверная СУБД, индексируемый поиск, постраничная выдача, отдельная настройка HTTPS, статики и учётных записей. В прототипе один корпус и шесть аудиторий.
