create table labours(
   id int auto_increment primary key,
   first_name varchar(50),
   last_name varchar(50),
   wage int,
   role varchar(50),
   email varchar(100)
);

create table attendance(
   id int auto_increment primary key,
   labour_id int not null,
   start_time datetime not null,
   end_time datetime default null,
   foreign key(labour_id) references labours(id)
);

create table skills(
   id int auto_increment primary key,
   labour_id int not null,
   skill varchar(100),
   foreign key(labour_id) references labours(id)
);
