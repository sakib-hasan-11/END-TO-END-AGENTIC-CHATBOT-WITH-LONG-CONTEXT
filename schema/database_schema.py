# CREATE DATABASE chatbot_db;

# USE chatbot_db;

# CREATE TABLE users (
#     id INT AUTO_INCREMENT PRIMARY KEY,

#     user_id VARCHAR(255) NOT NULL UNIQUE,

#     created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
# );

# CREATE TABLE conversations (

#     id INT AUTO_INCREMENT PRIMARY KEY,

#     user_id INT NOT NULL,

#     title VARCHAR(255) DEFAULT 'Default Chat',

#     created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

#     FOREIGN KEY (user_id)
#         REFERENCES users(id)
#         ON DELETE CASCADE
# );

# CREATE TABLE messages (

#     id INT AUTO_INCREMENT PRIMARY KEY,

#     conversation_id INT NOT NULL,

#     role ENUM(
#         'system',
#         'user',
#         'assistant'
#     ) NOT NULL,

#     content LONGTEXT NOT NULL,

#     created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

#     FOREIGN KEY (conversation_id)
#         REFERENCES conversations(id)
#         ON DELETE CASCADE
# );