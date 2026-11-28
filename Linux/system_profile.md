# System Profile

## 1. Hardware and Operating System Information

The following information was collected from the macOS workstation using system information commands.

| Component | Specification |
|---|---|
| CPU Model | Apple M5 |
| Number of CPU Cores | 10 |
| Total RAM | 16 GB |
| Available RAM | 61% free at the time of measurement (memory_pressure) |
| Primary Storage | 500.28 GB Apple NVMe SSD |
| Storage Model | APPLE SSD AP0512Z |
| Operating System | macOS 27.2.1 |
| Kernel Version | Darwin 27.2.0 |
| Architecture | ARM64 |

**Note:** This workstation runs macOS. macOS equivalents were used for hardware information instead of Linux-specific commands.

## 2. Binary Number Representation

### A. Decimal 75 to Binary

Divide the decimal number by 2 and record each remainder.

| Division | Quotient | Remainder |
|---|---:|---:|
| 75 / 2 | 37 | 1 |
| 37 / 2 | 18 | 1 |
| 18 / 2 | 9 | 0 |
| 9 / 2 | 4 | 1 |
| 4 / 2 | 2 | 0 |
| 2 / 2 | 1 | 0 |
| 1 / 2 | 0 | 1 |

Reading the remainders from bottom to top:

**75 (decimal) = 1001011 (binary)**

### B. Binary 110101 to Decimal

Using positional weights:

| Binary Digit | Position | Calculation |
|---|---:|---:|
| 1 | 5 | 1 × 2^5 = 32 |
| 1 | 4 | 1 × 2^4 = 16 |
| 0 | 3 | 0 × 2^3 = 0 |
| 1 | 2 | 1 × 2^2 = 4 |
| 0 | 1 | 0 × 2^1 = 0 |
| 1 | 0 | 1 × 2^0 = 1 |

Total = 32 + 16 + 0 + 4 + 0 + 1 = 53

**110101 (binary) = 53 (decimal)**

### C. Why Computers Use Binary

Computers use binary internally because electronic circuits can reliably represent two states, ON (1) and OFF (0), making data processing and storage efficient and reliable.

## 3. Commands Used

The following macOS commands were used to collect system information:

- sysctl -n machdep.cpu.brand_string
- sysctl -n hw.ncpu
- sysctl -n hw.memsize
- vm_stat
- memory_pressure
- diskutil list
- system_profiler SPNVMeDataType
- df -h
- sw_vers
- uname -a
