from langchain_core.messages import AIMessage, HumanMessage, SystemMessage


def build_langchain_messages(
    history,
    recent_fact_table,
    retrieved_facts,
):
    messages = []

    # Original System Prompt
    system_prompt = """ You are **SuperNova Assistant**, the AI travel assistant for **SuperNova**, a company that helps customers discover the best-value travel options.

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
    """

    for msg in history:
        if msg["role"] == "system":
            system_prompt = msg["content"]

            break

    if recent_fact_table:
        system_prompt += "\n\nCurrent User Memory:\n"

        MEMORY_FIELDS = [
            "career_goals",
            "preferences",
            "skills",
            "projects",
            "current_focus",
        ]

        for key in MEMORY_FIELDS:
            values = recent_fact_table.get(key, [])

            if not values:
                continue

            system_prompt += f"\n{key.replace('_', ' ').title()}:\n"

            for value in values:
                system_prompt += f"- {value}\n"

    # add returieved facts from vector data base .
    if retrieved_facts:
        system_prompt += "\n\nRelevant Past Memories:\n"

        for fact in retrieved_facts:
            system_prompt += f"\n{fact}\n"

    system_prompt += """

        Use the Current User Profile as the user's latest persistent profile.

        Use the Retrieved Historical Memories only when they are relevant to the user's current request.

        Do not mention these memories unless they help answer the question.

        """

    # now all the system messge_facts in one messge.
    messages.append(SystemMessage(content=system_prompt))

    for msg in history:
        if msg["role"] == "user":
            messages.append(HumanMessage(content=msg["content"]))

        elif msg["role"] == "assistant":
            messages.append(AIMessage(content=msg["content"]))

        elif msg["role"] == "system":  # already added .
            continue

    return messages
