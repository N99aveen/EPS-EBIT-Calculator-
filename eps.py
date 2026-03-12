# EPS & EBIT Calculator
# Mini Project - Business / Finance

import csv


# Function to calculate EPS
def calculate_eps(ebit, interest, tax_rate, shares):

    ebt = ebit - interest
    tax = ebt * tax_rate
    net_income = ebt - tax

    if shares == 0:
        eps = 0
    else:
        eps = net_income / shares

    return eps, net_income


# Function to analyze EPS
def eps_analysis(eps):

    if eps < 2:
        return "Low EPS (Poor performance)"

    elif eps >= 2 and eps < 5:
        return "Average EPS"

    else:
        return "High EPS (Good performance)"


# Function to save results
def save_results(data, company):

    filename = company + "_eps_analysis.csv"

    with open(filename, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow(["Company", "EBIT", "Interest", "Tax Rate", "Net Income", "EPS", "Analysis"])

        for row in data:
            writer.writerow([
                company,
                row["ebit"],
                row["interest"],
                row["tax_rate"],
                row["net_income"],
                row["eps"],
                row["analysis"]
            ])

    print("\nFile saved successfully:", filename)


# Main program
def main():

    print("===== EPS & EBIT Calculator =====")

    company = input("Enter Company Name: ")

    interest = float(input("Enter Interest Expense: "))
    tax_rate = float(input("Enter Tax Rate (Example 0.30): "))
    shares = int(input("Enter Number of Shares: "))

    results = []

    while True:

        ebit = float(input("\nEnter EBIT: "))

        eps, net_income = calculate_eps(ebit, interest, tax_rate, shares)

        analysis = eps_analysis(eps)

        print("\nCompany:", company)
        print("Net Income =", round(net_income, 2))
        print("EPS =", round(eps, 2))
        print("Analysis:", analysis)

        results.append({
            "ebit": ebit,
            "interest": interest,
            "tax_rate": tax_rate,
            "net_income": net_income,
            "eps": eps,
            "analysis": analysis
        })

        choice = input("\nDo you want to enter another EBIT? (yes/no): ")

        if choice.lower() != "yes":
            break

    print("\n------ Summary ------")

    for r in results:
        print("EBIT:", r["ebit"], "| EPS:", round(r["eps"], 2), "|", r["analysis"])

    save_results(results, company)


# Run the program
main()