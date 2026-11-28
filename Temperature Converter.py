#temperature converter
def convert_to_celsius(fahrenheit):
    return round((fahrenheit - 32) * 5 / 9, 2)


def convert_to_fahrenheit(celsius):
    return round((celsius * 9 / 5) + 32, 2)

    def main():
        user_input = input("Enter temperature (e.g., 32F or 0C): ").strip().upper() 
        temp,scale = validate_user_input(user_input)
        
        #Fahrenheit to Celsius conversion
        if scale == 'F':
            celsius = convert_to_celsius(temp)
            print(f"{user_input} degrees Fahrenheit is equal to {celsius} degrees Celsius.")
        elif scale == 'C':
            fahrenheit = convert_to_fahrenheit(temp)
            print(f"{user_input} degrees Celsius is equal to {fahrenheit} degrees Fahrenheit.")
        else:
            print("Invalid input. Please enter a valid temperature (e.g., 32F or 0C).")
        if __name__ == "__main__":
            main()
            