CREATE TABLE IF NOT EXISTS users
(
    id   int PRIMARY KEY,
    name varchar(255)    NOT NULL
);

INSERT INTO users (id, name)
VALUES
    (1, 'Alice'),
    (2, 'Bob'),
    (3, 'Charlie'),
    (4, 'Diana')
ON CONFLICT (id) DO NOTHING;

