import itertools
import string
import time


def check_dictionary_attack(password: str, company: str, department: str,
                            file_path: str = "corporate_passwords.txt") -> int | None:
    """Searches for the password inside a leaked database, replacing text with patterns."""
    try:
        # Template list check
        with open(file_path, 'r', encoding='utf-8') as file:
            leaked_list = file.read().splitlines()

        # If the user put their actual company or department, we convert it back
        # to the generic template tag so it matches the hacker list format.
        transformed_password = password
        if company:
            transformed_password = transformed_password.replace(company, "<COMPANY>")
        if department:
            transformed_password = transformed_password.replace(department, "<DEPARTMENT>")

        for rank, match in enumerate(leaked_list, start=1):
            if match.strip() == transformed_password:
                return rank

    except FileNotFoundError:
        print(f"⚠️ System Note: '{file_path}' not found.")
    return None


def run_brute_force_attack(password: str, max_length: int = 5) -> tuple[int, int] | None:
    """Tries to guess the password by trying every single combination up to max_length.

    Returns a tuple with (attempts, length_cracked) if successful.
    """
    # Character pool: Letters and numbers to make it realistic but fast
    chars = string.ascii_lowercase + string.digits
    attempts = 0

    # Iterates dynamically through lengths (e.g., 1 symbol, then 2, then 3...)
    for length in range(1, max_length + 1):
        for guess_tuple in itertools.product(chars, repeat=length):
            attempts += 1
            guess_str = "".join(guess_tuple)

            if guess_str == password:
                return attempts, length

    return None


def main():
    print("==================================================")
    print("🔒 WELCOME TO THE INTERACTIVE PASSWORD AUDIT TOOL 🔒")
    print("==================================================")

    # Context gathering to catch lazy corporate patterns!
    user_company = input("Enter your Company Name (e.g., Netflix): ").strip()
    user_department = input("Enter your Department (e.g., IT, Sales): ").strip()
    user_password = input("Enter the password to test: ").strip()

    if not user_password:
        print("❌ Error: You cannot scan an empty space. Try again!")
        return

    print("\n🔍 Phase 1: Scanning hacker database strings...")
    start_time = time.perf_counter()

    # Execute Phase 1: Dictionary lookup
    leaked_rank = check_dictionary_attack(user_password, user_company, user_department)

    if leaked_rank:
        end_time = time.perf_counter()
        print(f"❌ CRITICAL VULNERABILITY DETECTED!")
        print(f"Your password is in the leaked database! Rank: #{leaked_rank} most common.")
        print("A hacker would breach this account in 0.00 seconds using automated scripts.")
    else:
        print("✅ Clean! Your password is not listed in standard corporate leaks.")
        print("⚡ Phase 2: Initiating local brute-force simulation (Alphanumeric)...")

        # Execute Phase 2: Combinatorial Brute Force
        brute_result = run_brute_force_attack(user_password, max_length=5)
        end_time = time.perf_counter()

        if brute_result:
            attempts, length = brute_result
            print(f"\n🔓 CRACKED successfully!")
            print(f"-> Total attempts needed: {attempts:,}")
            print(f"-> Cracked at length: {length} characters.")
        else:
            print(f"\n💪 HIGH SECURITY!")
            print(f"The simulation stopped. The password is too complex for basic 1-5 char loops.")

    duration = round(end_time - start_time, 4)
    print("--------------------------------------------------")
    print(f"⏱️ Total auditing execution time: {duration} seconds.")
    print("==================================================")


if __name__ == '__main__':
    main()