import time

from core.model_loader import llm
from core.mysql_loader import MySQLService
from utils.message_builder import build_langchain_messages

from services.long_term_memory_service import LongTermMemoryService
from services.pinecone_service import PineconeService
from services.prototype_classifier import PrototypeClassifier
from services.redis_services import (
    initialize_chat,
    load_fact_memory,
    load_recent_history,
    load_redis_client,
    save_ai_message_redis,
    save_user_message_redis,
)

Pinecone = PineconeService()
prototype_classifier = PrototypeClassifier()

redis_client = load_redis_client()
mysql = MySQLService()
memory_service = LongTermMemoryService(mysql=mysql)


async def save_after_response(
    user_id: str,
    conversation_id: int,
    response: str,
):
    t0 = time.perf_counter()

    # ---------------- Redis Save ----------------
    save_ai_message_redis(
        user_id=user_id,
        ai_response=response,
    )

    t1 = time.perf_counter()

    # ---------------- Redis Trim ----------------
    redis_client.ltrim(
        f"chat_{user_id}",
        -21,
        -1,
    )

    t2 = time.perf_counter()

    # ---------------- PostgreSQL ----------------
    mysql.save_message(
        conversation_id,
        "assistant",
        response,
    )

    t3 = time.perf_counter()

    # ---------------- Long-term Memory ----------------
    await memory_service.update_memory(
        user_id=user_id,
        conversation_id=conversation_id,
    )

    t4 = time.perf_counter()

    print("\n" + "=" * 70)
    print("BACKGROUND TASK")
    print("=" * 70)
    print(f"save_ai_redis_ms      : {(t1 - t0) * 1000:.2f} ms")
    print(f"redis_trim_ms         : {(t2 - t1) * 1000:.2f} ms")
    print(f"save_ai_postgres_ms   : {(t3 - t2) * 1000:.2f} ms")
    print(f"memory_update_ms      : {(t4 - t3) * 1000:.2f} ms")
    print(f"background_total_ms   : {(t4 - t0) * 1000:.2f} ms")
    print("=" * 70 + "\n")


async def generate_response(
    user_id: str,
    user_input: str,
):
    t0 = time.perf_counter()

    initialize_chat(user_id)

    t1 = time.perf_counter()

    save_user_message_redis(
        user_id=user_id,
        user_query=user_input,
    )

    t2 = time.perf_counter()

    user_db_id = mysql.create_user_if_not_exists(user_id)

    t3 = time.perf_counter()

    conversation_id = mysql.get_or_create_active_conversation(user_db_id)

    t4 = time.perf_counter()

    print(f"conversation_id: {conversation_id}")

    # Save the USER message immediately.
    mysql.save_message(
        conversation_id,
        "user",
        user_input,
    )

    need_memory, score, query_embedding = prototype_classifier.needs_memory(
        user_query=user_input,
        threshold=0.5,
    )

    t5 = time.perf_counter()

    print(f"memory retrieval score : {score:.3f}")

    retrieved_facts = []

    if need_memory:
        retrieved_facts = Pinecone.search_memory(
            user_id=user_id, query=user_input, embedding=query_embedding
        )

    t6 = time.perf_counter()

    history = load_recent_history(user_id)

    t7 = time.perf_counter()

    recent_fact_table = load_fact_memory(user_id)

    t8 = time.perf_counter()

    messages = build_langchain_messages(
        history=history,
        recent_fact_table=recent_fact_table,
        retrieved_facts=retrieved_facts,
    )

    t9 = time.perf_counter()

    response = await llm.ainvoke(messages)

    t10 = time.perf_counter()

    time_report = {
        "initialize_chat_ms": round((t1 - t0) * 1000, 2),
        "save_user_message_redis_ms": round((t2 - t1) * 1000, 2),
        "create_user_if_not_exists_ms": round((t3 - t2) * 1000, 2),
        "get_or_create_conversation_ms": round((t4 - t3) * 1000, 2),
        "prototype_classifier_ms": round((t5 - t4) * 1000, 2),
        "pinecone_search_ms": round((t6 - t5) * 1000, 2),
        "load_recent_history_ms": round((t7 - t6) * 1000, 2),
        "load_fact_memory_ms": round((t8 - t7) * 1000, 2),
        "build_messages_ms": round((t9 - t8) * 1000, 2),
        "llm_response_ms": round((t10 - t9) * 1000, 2),
        "request_total_ms": round((t10 - t0) * 1000, 2),
    }

    print("\n" + "=" * 70)
    print("REQUEST TIMING")
    print("=" * 70)

    for step, duration in time_report.items():
        print(f"{step:<40}: {duration:>8.2f} ms")

    print("=" * 70 + "\n")

    return (
        response.content,
        conversation_id,
    )
