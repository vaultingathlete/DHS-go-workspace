-- Cvičení po 3. přednášce: databáze „Pracovníci“
-- Spuštění: celý skript vložte do SQLite a spusťte. Skript tabulky nejdřív smaže, takže ho lze spustit opakovaně (vrátí data do výchozího stavu).

DROP TABLE IF EXISTS mzdy;
DROP TABLE IF EXISTS dochazky;
DROP TABLE IF EXISTS vedeni;
DROP TABLE IF EXISTS uvazky;
DROP TABLE IF EXISTS typy_prace;
DROP TABLE IF EXISTS pracoviste;
DROP TABLE IF EXISTS zamestnanci;

CREATE TABLE zamestnanci (
  id_zamestnance INTEGER PRIMARY KEY,
  jmeno          TEXT NOT NULL,
  prijmeni       TEXT NOT NULL,
  pohlavi        TEXT,
  datnar         TEXT NOT NULL,
  kontakt        TEXT
);

CREATE TABLE pracoviste (
  id_pracoviste INTEGER PRIMARY KEY,
  nazev         TEXT NOT NULL
);

CREATE TABLE typy_prace (
  id_typu INTEGER PRIMARY KEY,
  nazev   TEXT NOT NULL,
  popis   TEXT
);

CREATE TABLE vedeni (
  id_vedeni      INTEGER PRIMARY KEY,
  od             TEXT NOT NULL,
  "do"           TEXT NOT NULL,
  id_zamestnance INTEGER NOT NULL REFERENCES zamestnanci(id_zamestnance),
  id_pracoviste  INTEGER NOT NULL REFERENCES pracoviste(id_pracoviste)
);

CREATE TABLE uvazky (
  id_uvazku      INTEGER PRIMARY KEY,
  od             TEXT NOT NULL,
  "do"           TEXT NOT NULL,
  id_zamestnance INTEGER NOT NULL REFERENCES zamestnanci(id_zamestnance),
  id_pracoviste  INTEGER NOT NULL REFERENCES pracoviste(id_pracoviste),
  velikost       REAL NOT NULL
);

CREATE TABLE mzdy (
  id_mzdy    INTEGER PRIMARY KEY,
  castka     REAL NOT NULL,
  datum      TEXT NOT NULL,
  za_obdobi  TEXT NOT NULL,
  id_uvazku  INTEGER NOT NULL REFERENCES uvazky(id_uvazku),
  komentar   TEXT
);

CREATE TABLE dochazky (
  id_dochazky INTEGER PRIMARY KEY,
  datum       TEXT NOT NULL,
  prichod     REAL,
  odchod      REAL,
  id_uvazku   INTEGER NOT NULL REFERENCES uvazky(id_uvazku),
  id_typu     INTEGER NOT NULL REFERENCES typy_prace(id_typu)
);

INSERT INTO zamestnanci VALUES
 (1, 'Jan',    'Novák',    'M',  '1985-03-12', 'jan.novak@firma.cz'),
 (2, 'Petra',  'Svobodová','Z',  '1990-07-25', 'petra.svobodova@firma.cz'),
 (3, 'Marek',  'Dvořák',   'M',  '1978-11-02', NULL),
 (4, 'Lucie',  'Černá',    'Z',  '1995-01-18', '+420 601 111 222'),
 (5, 'Tomáš',  'Procházka','M',  '1988-05-30', 'tomas.prochazka@firma.cz'),
 (6, 'Eva',    'Králová',  'Z',  '1982-09-09', NULL),
 (7, 'Pavel',  'Horák',    'M',  '2000-12-01', 'pavel.horak@firma.cz'),
 (8, 'Alex',   'Kučera',   NULL, '1999-04-04', NULL);

INSERT INTO pracoviste VALUES
 (1, 'Marketing'), (2, 'Prodej'), (3, 'Sklad'), (4, 'Účetnictví');

INSERT INTO typy_prace VALUES
 (1, 'Kancelář',        'Práce na pracovišti'),
 (2, 'Home office',     'Práce z domova'),
 (3, 'Služební cesta',  'Práce mimo sídlo firmy'),
 (4, 'Dovolená',        NULL);

INSERT INTO vedeni VALUES
 (1, '2019-01-01', '2022-12-31', 3, 2),
 (2, '2023-01-01', '9999-12-31', 5, 2),
 (3, '2021-06-01', '9999-12-31', 1, 1),
 (4, '2022-01-01', '9999-12-31', 6, 4);

INSERT INTO uvazky VALUES
 (1, '2019-01-01', '9999-12-31', 1, 1, 1.0),
 (2, '2020-03-01', '9999-12-31', 2, 1, 0.5),
 (3, '2020-03-01', '9999-12-31', 2, 2, 0.5),
 (4, '2018-05-15', '9999-12-31', 3, 2, 1.0),
 (5, '2021-09-01', '9999-12-31', 4, 3, 1.0),
 (6, '2022-01-01', '9999-12-31', 5, 2, 1.0),
 (7, '2017-02-01', '9999-12-31', 6, 4, 1.0),
 (8, '2023-10-01', '2024-09-30', 7, 3, 0.8);

INSERT INTO mzdy VALUES
 (1, 45000, '2026-02-10', '2026-01', 1, NULL),
 (2, 45000, '2026-03-10', '2026-02', 1, NULL),
 (3, 22000, '2026-02-10', '2026-01', 2, NULL),
 (4, 25000, '2026-03-10', '2026-02', 2, 'včetně prémie'),
 (5, 38000, '2026-02-10', '2026-01', 4, NULL),
 (6, 38000, '2026-03-10', '2026-02', 4, NULL),
 (7, 31000, '2026-03-10', '2026-02', 5, NULL),
 (8, 52000, '2026-03-10', '2026-02', 7, 'včetně odměny za projekt'),
 (9, 28000, '2026-03-10', '2026-02', 6, NULL);

INSERT INTO dochazky VALUES
 (1, '2026-03-02', 8.0, 16.5, 1, 1),
 (2, '2026-03-03', 8.5, 17.0, 1, 2),
 (3, '2026-03-04', NULL, NULL, 1, 4),
 (4, '2026-03-02', 7.5, 15.5, 4, 1),
 (5, '2026-03-03', 7.5, 15.5, 4, 1),
 (6, '2026-03-04', 9.0, 18.0, 4, 3),
 (7, '2026-03-02', 6.0, 14.0, 5, 1),
 (8, '2026-03-03', 6.0, 14.5, 5, 1),
 (9, '2026-03-02', 8.0, 16.0, 7, 2);
