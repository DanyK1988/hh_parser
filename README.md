# hh_parser
Parsing job postings from the biggest job portal in CIS

Description
This pyhton scraper created to fetch data from hh.ru automatically.  

The data get structured and saved in data base (Postgres).  
In the file hh.oy change the job description (line 43).  
Create connection to your db by adding .env file in root of the project.

Requirements:  
 - scrapy
 - selenimun
 - fake_useragent
 - sqlachemy

Fix later:
 - Column "Salary" is still None. This field on hh.ru has some unique features (might be 0, None, Number, range etc) so still working over it
 
