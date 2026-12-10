BEGIN;

- Дом
CREATE TABLE home (
    id SERIAL PRIMARY KEY,
    region TEXT NOT NULL CHECK (length(region) >= 2),
    city TEXT NOT NULL CHECK (length(city) >= 2)
);

-- Семья
CREATE TABLE people (
    id SERIAL PRIMARY KEY,
    surname TEXT NOT NULL,
    name TEXT NOT NULL,
    age INTEGER NOT NULL CHECK (age BETWEEN 0 AND 120),
    role TEXT NOT NULL CONSTRAINT people_role_check CHECK (role IN (
        'мама', 'папа', 'сын', 'дочь', 'бабушка', 'дедушка', 'внук', 'внучка',
        'брат', 'сестра', 'тётя', 'дядя', 'племянник', 'племянница', 'друг семьи', 'я', 'тетя',
        'двоюродный брат', 'двоюродная бабушка', 'другое'
    )),
    home_id INTEGER NOT NULL REFERENCES home(id) ON DELETE CASCADE,
    friendly_pets_count INTEGER DEFAULT 0
);

-- Питомцы
CREATE TABLE animals (
    id SERIAL PRIMARY KEY,
    nickname TEXT NOT NULL CHECK (length(nickname) >= 2),
    species TEXT NOT NULL,
    sex TEXT NOT NULL CHECK (sex IN ('М', 'Ж', 'не указан')),
    main_color TEXT NOT NULL CHECK (main_color IN (
        'чёрный', 'белый', 'серый', 'рыжий', 'коричневый', 'пятнистый', 'разноцветный', 'другое'
    )),
    age INTEGER NOT NULL CHECK (age BETWEEN 0 AND 40),
    body_type TEXT NOT NULL CHECK (body_type IN ('тощий', 'нормальный', 'упитанный', 'толстый')),
    sleep_place TEXT NOT NULL CHECK (sleep_place IN ('будка', 'лежанка', 'диван', 'кровать', 'домик', 'другое')),
    home_id INTEGER NOT NULL REFERENCES home(id) ON DELETE CASCADE
);

-- Отношение
CREATE TABLE relationship (
    person_id INTEGER NOT NULL REFERENCES people(id) ON DELETE CASCADE,
    animal_id INTEGER NOT NULL REFERENCES animals(id) ON DELETE CASCADE,
    attitude TEXT NOT NULL CHECK (attitude IN ('осторожно', 'нейтрально', 'дружелюбно', 'любит')),
    PRIMARY KEY (person_id, animal_id)
);

-- Питание
CREATE TABLE feeding (
    animal_id INTEGER PRIMARY KEY REFERENCES animals(id) ON DELETE CASCADE,
    main_food TEXT CHECK (length(main_food) >= 2),
    dislikes TEXT CHECK (length(dislikes) >= 2),
    favorite_treat TEXT CHECK (length(favorite_treat) >= 2)
);

commit;