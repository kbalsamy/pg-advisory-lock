-- create a task table
CREATE TABLE IF NOT EXISTS tasks (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    status VARCHAR(50) DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


-- insert some sample data into the task table 10 tassks with pending status
INSERT INTO tasks (title, description, status) VALUES
('Task 1', 'Description for Task 1', 'pending'),
('Task 2', 'Description for Task 2', 'pending'),
('Task 3', 'Description for Task 3', 'pending');  
('Task 4', 'Description for Task 4', 'pending'),
('Task 5', 'Description for Task 5', 'pending'),
('Task 6', 'Description for Task 6', 'pending'),
('Task 7', 'Description for Task 7', 'pending'),
('Task 8', 'Description for Task 8', 'pending'),
('Task 9', 'Description for Task 9', 'pending'),
('Task 10', 'Description for Task 10', 'pending');



