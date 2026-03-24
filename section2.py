def sacco_financial_record():
    member_name = input("Enter Member Name: ")
    member_id = input("Enter Member ID: ")
    total_savings = 0.0
    for month in range(1, 7):
        print(f"\n--- Month {month} ---")
        contribution = float(input(f"Month {month} Contribution (KES): "))
        total_savings += contribution
        
    print("\n--- SACCO Member Record ---")
    print(f"Name: {member_name}")
    print(f"ID: {member_id}")
    print(f"Total Savings: {total_savings} KES")

if __name__ == "__main__":
    sacco_financial_record()