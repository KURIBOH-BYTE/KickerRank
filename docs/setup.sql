-- Einmalig als root ausführen: legt Datenbank und Benutzer für KickerRank an.
-- Terminal:  mysql -u root -p < docs/setup.sql
-- Oder in MySQL Workbench öffnen und ausführen.
-- Das Skript kann mehrmals ausgeführt werden.

CREATE DATABASE IF NOT EXISTS kickerrank
CHARACTER SET utf8mb4;

DROP USER IF EXISTS 'kicker'@'localhost';
CREATE USER 'kicker'@'localhost' IDENTIFIED BY 'kicker';

GRANT SELECT, INSERT, UPDATE, DELETE, CREATE, REFERENCES
    ON kickerrank.* TO 'kicker'@'localhost';
