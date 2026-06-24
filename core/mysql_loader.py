# change the code for postgre just keep the function/object name as it is.

import json
import os

import psycopg
from dotenv import load_dotenv
from psycopg.rows import dict_row

load_dotenv()


class MySQLService:
    DEFAULT_CONVERSATION_TITLE = "Default Chat"

    def __init__(self):
        try:
            self.connection = psycopg.connect(
                host=os.getenv("POSTGRES_HOST"),
                port=int(os.getenv("POSTGRES_PORT")),
                user=os.getenv("POSTGRES_USER"),
                password=os.getenv("POSTGRES_PASSWORD"),
                dbname=os.getenv("POSTGRES_DATABASE"),
                row_factory=dict_row,
            )

            print("Successfully connected to PostgreSQL!")

            self.cursor = self.connection.cursor()

        except Exception as e:
            print(f"PostgreSQL Connection Error: {e}")

    def close(self):
        self.cursor.close()
        self.connection.close()

    def commit(self):
        self.connection.commit()

    def create_user_if_not_exists(self, user_id: str):
        query = """
            SELECT id
            FROM users
            WHERE user_id = %s
        """

        self.cursor.execute(query, (user_id,))

        user = self.cursor.fetchone()

        if user:
            return user["id"]

        insert_query = """
            INSERT INTO users(user_id)
            VALUES(%s)
            RETURNING id
        """

        self.cursor.execute(insert_query, (user_id,))

        user_id = self.cursor.fetchone()["id"]

        self.connection.commit()

        return user_id

    def get_or_create_active_conversation(
        self,
        user_db_id: int,
    ):
        query = """
            SELECT id
            FROM conversations
            WHERE user_id = %s
            LIMIT 1
        """

        self.cursor.execute(query, (user_db_id,))

        conversation = self.cursor.fetchone()

        if conversation:
            return conversation["id"]

        insert_query = """
            INSERT INTO conversations
            (
                user_id,
                title
            )
            VALUES
            (
                %s,
                %s
            )
            RETURNING id
        """

        self.cursor.execute(
            insert_query,
            (
                user_db_id,
                self.DEFAULT_CONVERSATION_TITLE,
            ),
        )

        conversation_id = self.cursor.fetchone()["id"]

        self.connection.commit()

        return conversation_id

    def save_message(
        self,
        conversation_id: int,
        role: str,
        content: str,
    ):
        query = """
            INSERT INTO messages
            (
                conversation_id,
                role,
                content
            )
            VALUES
            (
                %s,
                %s,
                %s
            )
            RETURNING id;
        """

        self.cursor.execute(
            query,
            (
                conversation_id,
                role,
                content,
            ),
        )

        message_id = self.cursor.fetchone()["id"]

        self.connection.commit()

        return message_id

    def count_user_messages(self, conversation_id: int):
        query = """
            SELECT COUNT(*) AS total
            FROM messages
            WHERE conversation_id = %s
            AND role = 'user'
        """

        self.cursor.execute(query, (conversation_id,))

        result = self.cursor.fetchone()

        return result["total"]

    def get_recent_user_messages(
        self,
        conversation_id: int,
        limit: int = 20,
    ):
        query = """
            SELECT content
            FROM messages
            WHERE conversation_id = %s
            AND role = 'user'
            ORDER BY created_at DESC
            LIMIT %s
        """

        self.cursor.execute(
            query,
            (
                conversation_id,
                limit,
            ),
        )

        messages = self.cursor.fetchall()

        return [message["content"] for message in reversed(messages)]
