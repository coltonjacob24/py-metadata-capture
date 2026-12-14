import sys
import time

from scapy.all import Ether, PcapReader
from scapy.config import conf


def main() -> int:
    packets_received = 0
    bytes_received = 0
    ethernet_frames = 0
    undecoded_frames = 0

    first_timestamp = None
    last_timestamp = None

    started = time.monotonic()

    if conf.l2types.num2layer.get(1) is not Ether:
        print(
            "Ethernet link-layer registration missing.",
            file=sys.stderr,
        )
        return 1

    try:
        with PcapReader(sys.stdin.buffer) as reader:
            print(
                "PCAP stream initialized.",
                file=sys.stderr,
                flush=True,
            )

            for packet in reader:
                packets_received += 1
                bytes_received += len(packet.original)

                if isinstance(packet, Ether):
                    ethernet_frames += 1
                else:
                    undecoded_frames += 1

                if first_timestamp is None:
                    first_timestamp = packet.time

                    print(
                        f"First packet: {packet.summary()}",
                        file=sys.stderr,
                        flush=True,
                    )

                last_timestamp = packet.time

    except KeyboardInterrupt:
        pass

    except Exception as exc:
        print(
            f"Capture stream error: {exc}",
            file=sys.stderr,
        )
        return 1

    elapsed = time.monotonic() - started

    packets_per_second = (
        packets_received / elapsed if elapsed > 0 else 0
    )

    print("\nCapture stream statistics")
    print("-------------------------")
    print(f"packets_received={packets_received}")
    print(f"bytes_received={bytes_received}")
    print(f"ethernet_frames={ethernet_frames}")
    print(f"undecoded_frames={undecoded_frames}")
    print(f"elapsed_seconds={elapsed:.6f}")
    print(f"packets_per_second={packets_per_second:.2f}")
    print(f"first_timestamp={first_timestamp}")
    print(f"last_timestamp={last_timestamp}")

    return 1 if undecoded_frames else 0


if __name__ == "__main__":
    raise SystemExit(main())

