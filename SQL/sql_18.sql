/*
1.datediff: difference 

id   joining_date    today_date     duration 
1    1-2-2017        24-9-26         10  yr 
2    1-5-2020        24-9-26         6   yr 
=============
1.index and query  : 
2.run normal  query  
3. check the execution plan  using  -----> explain  function 
4. create the index like  : ----->create index id_last_name on table name (last_name)
5.compare  : 
	before index : 
	no suitable index 
	     | 
	full table scan 
	     | 
	more  rows explained 
	after index :
	
	idx_last_name 
		|
	index lookup
		|
	fewer rows examined 

=================
string function  : 

1. concat ()
2. upper 
3. lower
4. substr ----> use part of  the  string 
5. left 
6. right 
7. trim 
8. replace 

*/ 
use dishant;

CREATE TABLE products (
    product_id INT PRIMARY KEY,
    product_name VARCHAR(100),
    product_code VARCHAR(50),
    category VARCHAR(50)
);

INSERT INTO products
VALUES
(1, 'Laptop', ' lap-101 ', 'Electronics'),
(2, 'Mouse', 'MOU-202', 'electronics'),
(3, 'Keyboard', ' key-303 ', 'ELECTRONICS'),
(4, 'Monitor', 'MON-404', 'Electronics'),
(5, 'Printer', ' pri-505 ', 'Office');

select * from products; 

select product_name , product_code , 
concat(product_name,"-",product_code) as full_name 
from   products;

select product_id , 
lower(product_name) as lower_case 
from products;

select product_id , 
upper(product_name) as upper_case 
from products;

select product_id ,product_code ,
trim(product_code) as remove_space 
from products; 

select product_id ,product_code ,
left(product_code,3) as left_word
from products;  

select product_id ,product_code ,
right(product_code,3) as right_word
from products;  

select product_id ,product_code ,category,
replace(category,"Electronics","ELE") as replace_word
from products;  

-- substr() 
select product_id ,product_code ,
substr(product_code,1,4) as substr_word
from products;  

 -- ======================== index quey : 
 explain
 select *  from  products;

 -- ====== create  index : 
 -- Check existing indexes
SHOW INDEX FROM products;

-- Remove old index if it already exists
DROP INDEX id_product_id ON products;

-- Create index
CREATE INDEX id_product_id
ON products(product_id);

-- Check data
explain
SELECT * FROM products
where product_id =3;

