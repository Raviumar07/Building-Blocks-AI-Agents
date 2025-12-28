"""
Memory: Stores and retrieves relevant information across interactions.
This component maintains conversation history and context to enable coherent multi-turn interactions.

More info: https://platform.openai.com/docs/guides/conversation-state?api-mode=responses
"""

from openai import OpenAI

client=OpenAI()

def ask_joke_without_memory():
    response=client.responses.create(
        model="gpt-4o-mini",
        input=[
            {"role":"user","content":"Tell me a joke about programming"},
        ],
    )

    return response.output_text


def ask_follow_up_questions():
    response=client.responses.create(
        model="gpt-40-mini",
        input=[
            {"role": "user","content" : "What was my previous question?"},
        ],
    )

    return response.output_text


def ask_follow_up_auestion_memory(joke_questions):
    response=client.responses.create(
        model="gpt-4o-mini",
        input=[
            {"role" : "user" , "content" : "Tell me a joke about Programming?"},
            {"role" : "assistant" , "content" : joke_questions},
            {"role" : "user", "content" : "What was my last question?"},
        ],
    )

    return response.output_text



if __name__ == "__main__":
    #First Ask a joke
    joke_questions=ask_joke_without_memory()
    print(joke_questions)

    confused_questions=ask_follow_up_questions()
    print(confused_questions)

    follow_up=ask_follow_up_auestion_memory(joke_questions)
    print(follow_up)

    