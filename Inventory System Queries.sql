-- Reseting Database
DROP TABLE role;
DROP TABLE category;
DROP TABLE user_list;
DROP TABLE reoprt;
DROP TABLE product;
DROP TABLE order_list;
DROP TABLE detail_list;

-- Creating Tables 

CREATE TABLE role(
    id INT PRIMARY KEY NOT NULL,
    name VARCHAR(20)

);

CREATE TABLE category(
    id INT PRIMARY KEY NOT NULL,
    name VARCHAR(20)
);

CREATE TABLE user_list(
    id INT PRIMARY KEY NOT NULL,
    fname VARCHAR(20),
    lname VARCHAR(20),
    birthday DATE,
    role_id INT ,
    FOREIGN KEY (role_id) REFERENCES role(id) ON DELETE SET NULL
);

CREATE TABLE report(
    id INT PRIMARY KEY NOT NULL,
    type VARCHAR(20),
    report_date DATE,
    user_id INT ,
    FOREIGN KEY (user_id) REFERENCES user_list(id) ON DELETE SET NULL
);

CREATE TABLE product (
    sku INT PRIMARY KEY NOT NULL,
    name VARCHAR(20),
    price DECIMAL(10,2),
    qty INT ,
    cat_id INT,
    FOREIGN KEY (cat_id) REFERENCES category(id) ON DELETE CASCADE
);

CREATE TABLE order_list(
    id INT PRIMARY KEY NOT NULL,
    status VARCHAR(20),
    order_date DATE,
    qty INT,
    user_id INT,
    FOREIGN KEY (user_id) REFERENCES user_list(id) ON DELETE SET NULL
);

CREATE TABLE detail_list(
    order_id INT NOT NULL,
    product_id INT NOT NULL,
    qty INT,
    total_value DECIMAL(10,2),
    PRIMARY KEY(order_id,product_id)
);





