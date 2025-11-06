#!/usr/bin/env python3
# Created by: [Bestin]
# Created on: Nov 2025
# This program asks if the user is rich or good looking
# and decides if they can date the grandparents' grandchild.


def main():
    print("=== Grandparent Dating Approval Program ===")

    # Ask user inputs
    rich = input("Are you rich? (yes/no): ").strip().lower()
    good_looking = input("Are you really good looking? (yes/no): ").strip().lower()

    # Input validation and decision making
    if rich not in ["yes", "no"] or good_looking not in ["yes", "no"]:
        print("Invalid input. Please answer with 'yes' or 'no'.")
    # approval conditions
    elif rich == "yes" and good_looking == "yes":
        print("You can date their grandchild!")
    else:
        print("Sorry, you are not approved.")

    # Program finished message
    print("Program finished.")


if __name__ == "__main__":
    main()
