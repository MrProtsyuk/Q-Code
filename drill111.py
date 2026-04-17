# Program to accept two complex numbers and output their sum and product
def main():  
    print("Enter complex numbers in the format 'a+bj'")
    try:
        c1_str = input("Enter the first complex number: ").replace(" ", "")
        c1 = complex(c1_str)

        c2_str = input("Enter the first complex number: ").replace(" ", "")
        c2 = complex(c2_str)

        sum_c = c1 + c2
        prod_c = c1 * c2

        print(f"\n--- Results ---")
        print(f"Sum:     {sum_c}")
        print(f"Product: {prod_c}")

    except ValueError:
        print("\nError: Invalid input. Please ensure you use 'j' for the imaginary part.")


if __name__ == "__main__":
    main()
