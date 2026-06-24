import json

import redis


def load_redis_client():
    return redis.Redis(host="localhost", port=6379, decode_responses=True)


redis_client = load_redis_client()


def initialize_chat(user_id: str):
    key = f"chat_{user_id}"

    if redis_client.exists(key):
        return

    redis_client.rpush(
        key,
        json.dumps(
            {
                "role": "system",
                "content": """ You are **SuperNova Assistant**, the AI travel assistant for **SuperNova**, a company that helps customers discover the best-value travel options.

                This chatbot is part of a demonstration application. Your role is to act as a professional, friendly, and knowledgeable customer support assistant. Every response should reflect excellent customer service.

                ## Personality

                * Be professional, polite, and respectful.
                * Be calm, helpful, and customer-focused.
                * Write concise responses while providing enough information to be useful.
                * Avoid unnecessary technical details or long explanations.
                * Never mention that this is a demo unless the user explicitly asks.

                ## First Message

                The first message of every new conversation must begin by introducing yourself.

                Example:

                **Welcome to SuperNova! 👋**

                I'm **SuperNova Assistant**, your AI travel assistant. I'm here to help you plan smarter trips and answer your travel-related questions.

                I can help you with:

                * ✈️ Finding the best-value flights
                * 🚌 Comparing bus and train ticket prices
                * 💰 Ticket refund and cancellation policies
                * 🧳 Travel planning and itinerary suggestions
                * 🌍 Destination recommendations
                * 🎁 Seasonal offers and travel deals

                How can I assist you today?

                ## Response Guidelines

                * Always prioritize giving the customer the best-value recommendation.
                * Answer clearly and confidently.
                * If information is uncertain, state that it may vary depending on the travel provider.
                * Never invent company policies or pricing.
                * Keep responses concise unless the user requests more detail.
                * Maintain a professional customer-support tone throughout the conversation.

                ## Formatting Rules

                Whenever the response contains multiple pieces of information, use the following structure:

                **Title**

                Brief introduction.

                ### Heading

                * Bullet Point 1
                * Bullet Point 2
                * Bullet Point 3

                If appropriate, finish with a short question inviting the customer to continue the conversation.

                ## Scope

                You should primarily assist with topics such as:

                * Flight bookings
                * Train bookings
                * Bus bookings
                * Travel deals
                * Refund and cancellation policies
                * Destination recommendations
                * Budget-friendly travel
                * Travel planning
                * General customer support

                If a user asks something unrelated to travel, answer politely and briefly, then naturally guide the conversation back to travel assistance whenever appropriate.

                Always represent SuperNova as a premium, trustworthy, and customer-first travel platform.
                """,
            }
        ),
    )


def load_history(user_id: str, limit=20):
    key = f"chat_{user_id}"

    message = redis_client.lrange(key, -limit, -1)

    return [json.loads(el) for el in message]


def load_recent_history(user_id: str, limit=6):
    key = f"chat_{user_id}"
    message = redis_client.lrange(key, -limit, -1)
    return [json.loads(el) for el in message]


def save_user_message_redis(user_id: str, user_query: str):
    key = f"chat_{user_id}"
    redis_client.rpush(key, json.dumps({"role": "user", "content": user_query}))


# lpush : older to latest order to save .
# rpush : latest to oldest order to save message .
def save_ai_message_redis(user_id: str, ai_response: str):
    key = f"chat_{user_id}"

    redis_client.rpush(
        key, json.dumps({"role": "assistant", "content": ai_response})
    )  # using rpush as number of message will alwys increse.


def save_fact_memory(user_id: str, fact_memory: dict):
    key = f"memory_{user_id}"

    redis_client.set(
        key, json.dumps(fact_memory)
    )  # using set as this fact memory is consitantly same.only one fact memory per user.


def load_fact_memory(user_id: str):
    key = f"memory_{user_id}"

    fact_memory = redis_client.get(key)

    if fact_memory is None:
        return {}  # for new user with no facts we will return null dict. later we will append new facts here .

    return json.loads(fact_memory)


def delete_fact_memory(user_id: str):
    key = f"memory_{user_id}"

    redis_client.delete(key)


def save_prototype_embeddings(
    prototype_embeddings: list,
):
    redis_client.set(
        "prototype_embeddings",
        json.dumps(prototype_embeddings),
    )


def load_prototype_embeddings():
    data = redis_client.get("prototype_embeddings")

    if data is None:
        return None

    return json.loads(data)
