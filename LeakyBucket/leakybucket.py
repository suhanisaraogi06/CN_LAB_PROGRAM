
import random
import time

NO_OF_PACKETS = 10

def generate_packet():
    return random.randint(1, 5) * 10


def leaky_bucket():
    packet_sizes = [generate_packet() for _ in range(NO_OF_PACKETS)]

    print("LEAKY BUCKET ALGORITHM")
    print("----------------------")

    for i, size in enumerate(packet_sizes):
        print(f"Packet [{i + 1}]: {size} bytes")

    output_rate = int(input("\nEnter the output rate: "))
    bucket_size = int(input("Enter the bucket size: "))

    if output_rate <= 0 or bucket_size <= 0:
        print("Output rate and bucket size must be positive.")
        return

    remaining = 0

    for i, packet in enumerate(packet_sizes):

        print(f"\n\nIncoming Packet: {packet} bytes")

        if packet > bucket_size:
            print("Packet size exceeds bucket capacity - PACKET REJECTED")
            continue

        if packet + remaining > bucket_size:
            print("Bucket capacity exceeded - PACKET REJECTED")
            continue

        remaining += packet

        print(f"Bytes remaining to transmit: {remaining}")

        transmission_time = random.randint(1, 4) * 10

        print(f"Time left for transmission: {transmission_time} units")

        for clock in range(10, transmission_time + 1, 10):
            time.sleep(1)

            if remaining > 0:
                if remaining <= output_rate:
                    transmitted = remaining
                    remaining = 0
                else:
                    transmitted = output_rate
                    remaining -= output_rate

                print(f"Packet of size {transmitted} bytes transmitted")
                print(f"Bytes remaining: {remaining}")

            else:
                print(f"Time left: {transmission_time - clock} units")
                print("No packets to transmit!")

    print("\nTransmission completed.")
    print(f"Remaining bytes in bucket: {remaining}")


if __name__ == "__main__":
    leaky_bucket()
