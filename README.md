# 1. Подготовка окружения

Создайте виртуальное окружение

python -m venv venv 

Активируйте виртуальное окружение

Windows:

venv\Scripts\activate    

Linux/Mac:

source venv/bin/activate

# 2. Установка зависимостей

pip install -r requirements.txt  

если выдает ошибку, можно установить всё по отдельности

# 3. Инициализация базы данных

flask db init

flask db migrate -m "Initial migration"

flask db upgrade

# 4. Создание базы данных

python fill_movies.py

# 5. Запуск сайта

python run.py

#Всё пишется в vs code либо cmd/терминале линукса. Для astra linux надо писать pip3/python3 etc..
