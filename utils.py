def compute_chat_reply(intent):
    """
    Generate a chatbot reply based on the predicted intent.
    
    Parameters:
        intent (str): The intent predicted by the model (e.g., 'support', 'pricing')

    Returns:
        str: A user-friendly chatbot response message
    """
    if intent == "support":
        return "Sure! Let me know what you need help with."

    elif intent == "pricing":
        return "Our pricing plans are flexible. Visit https://rather.chat/pricing for details."

    elif intent == "human_agent":
        return "I'll connect you to a human agent now. Please wait..."

    elif intent == "greeting":
        return "Hello there! How can I assist you today?"

    elif intent == "platform_info":
        return "RatherChat is a WhatsApp automation platform that helps businesses chat smarter."

    elif intent == "fallback" or not intent:
        return "I'm still learning. Could you please rephrase that or type 'help' for options?"

    else:
        # Unknown or unhandled intent
        return "I'm not sure how to help with that yet. Can you try asking in a different way?"
