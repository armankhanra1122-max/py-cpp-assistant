def respond(prompt: str) -> str:
    q = prompt.lower().strip()

    if "python" in q or "script" in q or "automation" in q:
        return (
            "Python Script Starter:\n"
            "1. Input aur validation separate rakhein.\n"
            "2. Functions chotay aur clear banayein.\n"
            "3. Error handling ke liye try/except istemal karein."
        )
    if "c++" in q or "cpp" in q:
        return (
            "C++ Program Starter:\n"
            "1. #include <iostream> aur int main() se clean structure banayein.\n"
            "2. Variables aur loops ka type clear rakhein.\n"
            "3. Compile kar ke warnings zaroor check karein."
        )
    if "plan" in q or "step" in q or "task" in q:
        return (
            "Action Plan:\n"
            "1. Pehle ek chota aur clear goal fix karein.\n"
            "2. Sab se zaroori 2–3 steps likhein.\n"
            "3. Aik step complete kar ke aglay par jayein."
        )
    return (
        f"Aap ne likha: '{prompt}'\n"
        "Isay aik clear kaam mein badalne ke liye batayein ke aap Python ya C++ mein kya banana chahte hain."
    )


def main():
    print("Smart CLI Helper (likhein 'exit' band karne ke liye)")
    while True:
        user_input = input("\nAap: ").strip()
        if not user_input:
            continue
        if user_input.lower() == "exit":
            print("Allah hafiz!")
            break
        print("\nHelper:\n" + respond(user_input))


if __name__ == "__main__":
    main()
  
