
def crc_division(data, divisor):
    data = list(data)
    divisor_len = len(divisor)

    for i in range(len(data) - divisor_len + 1):
        if data[i] == '1':
            for j in range(divisor_len):
                data[i + j] = str(
                    int(data[i + j]) ^ int(divisor[j])
                )

    return ''.join(data[-(divisor_len - 1):])


# Sender side
print("CRC ERROR DETECTION")

data = input("Enter the data bits: ")
divisor = input("Enter the divisor bits: ")

if (not data or not divisor or
    any(bit not in '01' for bit in data + divisor) or
    len(divisor) < 2 or divisor[0] != '1' or divisor[-1] != '1'):

    print("Invalid input! Enter valid binary data and divisor.")

else:
    # Append zeros to the data
    appended_data = data + '0' * (len(divisor) - 1)

    # Calculate CRC remainder
    crc = crc_division(appended_data, divisor)

    # Generate transmitted data
    transmitted_data = data + crc

    print("\n--- Sender Side ---")
    print("Original Data:", data)
    print("Appended Data:", appended_data)
    print("CRC Remainder:", crc)
    print("Transmitted Data:", transmitted_data)

    # Receiver side
    print("\n--- Receiver Side ---")

    remainder = crc_division(transmitted_data, divisor)

    print("Received Data:", transmitted_data)
    print("Remainder:", remainder)

    if '1' not in remainder:
        print("No Error Detected!")
    else:
        print("Error Detected!")
