
You have used a lot of databases in your application, be it  relationald database (Azure SQL) or NoSQL database(Cosmos DB) etc. But do you actually know what happens under the hood when you try to 
save data in a database or retrive data from a database?

On a very fundament level, database engine perform two functions.
- you give it data and it stores it for you
- You request it later,it gives it back to you

As an application developer, understanding what the storge enginer is doing under the hood can help you to tune storage engine to perform well on your application workloads.
There arwe two families of storage engines
- log-structured storage engines
- page oriented storage engines

Consider the simplest databse engine implemented by db_set() and db_get().
YOu add data to the database using the db_set function and retreive data using the db_get fuction.
The add function accept a key-value pair separated by a comma. The the key need to a string and the value can be anything
No that we append to the database so existing key are not overwritten. The get function retrieves the latest key if they are duplicates.

The db_set performance is really good for this toy db engine, its complexity is O(1). However the db_get functin is not really efficient because you need to search the entire 
file from top to bottom to find the key you are looking for. the complexity is O(n). This means that when you double the data, the time it takes to search the database also doubles. 

Real database use a log (an append only sequency of records to a file) like this toy example. However they have more issue to deal with
- The need to handle concurrency
- Reclaiming disk space so logs doesnt grow forever
- Handling errors 
- Handling partially writtern records. 

How can we improve the peformance of the db_get function? we need an addition data structure, index.
The general idea of an index is to store an additional metadata about your database which helps you locate the data you want.
Depending on how you want to search your data, you may need several indexes on ydifferent part of your our data.
Note that adding indexes although speeds up read, it incurs addition wrtie overhead. This is because index need to updated any time data is written
 Therefore choose indexes that gives your applicatin the best peformances. 

