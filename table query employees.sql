create database myimps;
use myimps;
alter database myimps read only = 0 ;
create table employees(
						name varchar(50),
                        weight int,
                        height int
                        );
insert into employees 
values('amin',75,180),('mahdi',90,190),('mohammad',75,175),('ahmad',60,175);