import os
import socket
import sys

def ultimate_scan():
    try:
        print(f"{'#'*60}")
        print(f"{' '*15} NETWATCHER v2.0: ULTIMATE EDITION")
        print(f"{'#'*60}")

        # Основные данные
        print("\n[ >>> IP CONFIGURATION <<< ]")
        os.system("ipconfig | findstr /R \"IPv4 Gateway\"")

        # Соседи по сети
        print("\n[ >>> LOCAL NETWORK NEIGHBORS (ARP) <<< ]")
        os.system("arp -a")

        # Активные соединения
        print("\n[ >>> ACTIVE CONNECTIONS <<< ]")
        os.system("netstat -n | findstr ESTABLISHED")

    except Exception as e:
        print(f"\n[!] ПРОИЗОШЛА ОШИБКА: {e}")

if __name__ == "__main__":
    ultimate_scan()
    print("\n" + "="*60)
    # Эта строка — твой "якорь". Пока не нажмешь Enter, окно не закроется.
    input("СКАН ЗАВЕРШЕН. Нажми ENTER, чтобы закрыть это окно...")
