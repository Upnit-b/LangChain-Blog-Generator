from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()

def main():
    #define the chat model
    chat_model = ChatGroq(
        model="meta-llama/llama-4-maverick-17b-128e-instruct")

    print("Hello from basic-blog-generator!\n\n")

    # Initialize basic chat history
    chat_history = []

    while True:
        print("Provide ideas or topics for the blog post. Type exit to quit.")

        topic = input("Enter blog post topic: ")

        if topic.lower() == "exit":
            print("Exiting blog post generator")
            break

        user_idea_input = input("Any specific ideas or instructions or type exit to quit: ")

        if user_idea_input.lower() == "exit":
            print("Exiting blog post generator")
            break

        prompt = ChatPromptTemplate.from_messages([
            ("system",
             "You are a creative and professional blog post writer with deep experience in {topic}."),
            ("human",
             "Write a professional blog post about {topic} in no more than 500 words."),
            ("human", "{extra_instructions}")
        ])

        messages = prompt.format_messages(topic=topic, extra_instructions=user_idea_input)

        # Add history
        final_messages = chat_history + messages

        response = chat_model.invoke(final_messages)

        print("\n--- Blog Post ---\n")
        print(response.content)

        # Store conversation memory
        chat_history.append(HumanMessage(content=topic))
        chat_history.append(AIMessage(content=response.content))


if __name__ == "__main__":
    main()
