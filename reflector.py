def reflect_answer(answer):

    improved = "Improved Research Results:\\n\\n"

    for item in answer:
        improved += f"- {item}\\n"

    improved += "\\nReflection Completed Successfully."

    return improved