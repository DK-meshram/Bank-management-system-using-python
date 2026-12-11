

accounts = {}          
next_acc_no = 1001     


def get_amount(message):
    """Ask for a positive amount. Returns None if the input is invalid."""
    try:
        amount = round(float(input(message)), 2)
    except ValueError:
        print("Invalid amount.")
        return None
    if not 0 < amount <= 10000000:
        print("Amount must be more than 0 and at most 1,00,00,000.")
        return None
    return amount


def login():
    """Check account number and PIN. Returns the account number or None."""
    acc_no = input("Enter account number: ").strip()
    pin = input("Enter PIN: ").strip()
    if acc_no in accounts and accounts[acc_no]["pin"] == pin:
        return acc_no
    print("Wrong account number or PIN.")
    return None


def add_history(acc_no, kind, amount):

    accounts[acc_no]["history"].append((kind, amount, accounts[acc_no]["balance"]))


def create_account():
    global next_acc_no
    name = input("Enter your name: ").strip()
    if not name.replace(" ", "").isalpha():
        print("Name should contain only letters.")
        return
    pin = input("Set a 4-digit PIN: ").strip()
    if len(pin) != 4 or not pin.isdigit():
        print("PIN must be exactly 4 digits.")
        return
    amount = get_amount("Enter opening deposit: ")
    if amount is None:
        return

    acc_no = str(next_acc_no)
    next_acc_no += 1
    accounts[acc_no] = {"name": name, "pin": pin, "balance": amount, "history": []}
    add_history(acc_no, "Opening deposit", amount)
    print("Account created. Your account number is", acc_no)


def deposit():
    acc_no = login()
    if acc_no is None:
        return
    amount = get_amount("Enter amount to deposit: ")
    if amount is None:
        return
    accounts[acc_no]["balance"] = round(accounts[acc_no]["balance"] + amount, 2)
    add_history(acc_no, "Deposit", amount)
    print(f"Deposited. New balance: Rs. {accounts[acc_no]['balance']:.2f}")


def withdraw():
    acc_no = login()
    if acc_no is None:
        return
    amount = get_amount("Enter amount to withdraw: ")
    if amount is None:
        return
    if amount > accounts[acc_no]["balance"]:
        print("Insufficient balance.")
        return
    accounts[acc_no]["balance"] = round(accounts[acc_no]["balance"] - amount, 2)
    add_history(acc_no, "Withdraw", amount)
    print(f"Withdrawn. New balance: Rs. {accounts[acc_no]['balance']:.2f}")


def transfer():
    sender = login()
    if sender is None:
        return
    receiver = input("Enter receiver's account number: ").strip()
    if receiver not in accounts:
        print("Receiver account not found.")
        return
    if receiver == sender:
        print("You cannot transfer to your own account.")
        return
    amount = get_amount("Enter amount to transfer: ")
    if amount is None:
        return
    if amount > accounts[sender]["balance"]:
        print("Insufficient balance.")
        return
    accounts[sender]["balance"] = round(accounts[sender]["balance"] - amount, 2)
    accounts[receiver]["balance"] = round(accounts[receiver]["balance"] + amount, 2)
    add_history(sender, "Sent to " + receiver, amount)
    add_history(receiver, "Received from " + sender, amount)
    print("Transfer successful.")


def show_details():
    acc_no = login()
    if acc_no is None:
        return
    acc = accounts[acc_no]
    print("\nAccount number:", acc_no)
    print("Name          :", acc["name"])
    print(f"Balance       : Rs. {acc['balance']:.2f}")


def show_history():
    acc_no = login()
    if acc_no is None:
        return
    print("\nTransaction history:")
    for number, (kind, amount, balance) in enumerate(accounts[acc_no]["history"], 1):
        print(f"{number}. {kind}: Rs. {amount:.2f} | Balance: Rs. {balance:.2f}")


def close_account():
    acc_no = login()
    if acc_no is None:
        return
    if input("Are you sure? (y/n): ").strip().lower() == "y":
        acc = accounts.pop(acc_no)
        print(f"Account closed. Collect Rs. {acc['balance']:.2f}")
    else:
        print("Cancelled.")


def main():
    #TODO
    # menu choice -> (label, function)
    menu = {
        "1": ("Create account", create_account),
        "2": ("Deposit", deposit),
        "3": ("Withdraw", withdraw),
        "4": ("Transfer money", transfer),
        "5": ("Account details / balance", show_details),
        "6": ("Transaction history", show_history),
        "7": ("Close account", close_account),
    }
    while True:
        print("\n===== BANK MANAGEMENT SYSTEM =====")
        for key, (label, _) in menu.items():
            print(f"{key}. {label}")
        print("8. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == "8":
            print("Thank you for banking with us!")
            break
        elif choice in menu:
            menu[choice][1]()
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()