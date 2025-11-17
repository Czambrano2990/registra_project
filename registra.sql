create database if not exists db_registra1;

use db_registra1;

create table if not exists tbl_student (
st_ID INT auto_increment primary key,
first_name varchar(50),
last_name varchar(59),
birth_date date,
email varchar(100)
);