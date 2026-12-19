drop
database if exists weapon_database;

CREATE
DATABASE weapon_database;

use
weapon_database;

create TABLE weapon_quality
(
    qid        int PRIMARY KEY,
    quality    varchar(20),
    level_down int,
    level_top  int,
    color      varchar(20)
);

create TABLE weapon_source
(
    source varchar(20) PRIMARY KEY,
    title  varchar(100)
);

create TABLE weapon_base
(
    kind varchar(20) PRIMARY KEY,
    base varchar(100)
);

create TABLE weapon_special
(
    sid          int PRIMARY KEY auto_increment,
    name         varchar(50),
    physics      int,
    fire int ,
    ice int ,
    electr INT,
    poison int ,
    story varchar(100),
    base varchar (10),
    bases varchar (10),
    color varchar(20),
    effect varchar (30),
    source varchar (10),
    ico varchar (20),
    leve int,
    quality varchar (10),
    title varchar(10),
    attack_speed double (2,1)
);
