#!/bin/bash
# Author: Kabir (GitHub: kabir2216)
# Purpose: Generate a system information report

echo "=========================================="
echo "       SYSTEM INFORMATION REPORT"
echo "=========================================="
echo "Name: Kabir"
echo "Roll Number: REPLACE_WITH_ROLL_NUMBER"
echo "Date: $(date)"
echo ""

echo "----- CPU INFORMATION -----"

if [[ "$(uname -s)" == "Darwin" ]]; then
    echo "CPU Model: $(sysctl -n machdep.cpu.brand_string)"
    echo "CPU Cores: $(sysctl -n hw.ncpu)"
else
    lscpu | grep -E 'Model name|^CPU\(s\):'
fi

echo ""
echo "----- MEMORY INFORMATION -----"

if [[ "$(uname -s)" == "Darwin" ]]; then
    TOTAL_BYTES=$(sysctl -n hw.memsize)
    FREE_PERCENT=$(memory_pressure | awk '/System-wide memory free percentage/ {gsub("%","",$NF); print $NF}')
    awk -v total="$TOTAL_BYTES" -v free="$FREE_PERCENT" 'BEGIN {
        printf "Total Memory: %.2f GB\n", total/1073741824
        printf "Estimated Used Memory: %.2f GB\n", total*(100-free)/100/1073741824
    }'
else
    free -h | awk '/Mem:/ {print "Total Memory: "$2"\nUsed Memory: "$3}'
fi

echo ""
echo "----- TOP 3 PROCESSES BY CPU USAGE -----"
ps -Ao pid,comm,%cpu | sort -k3 -nr | head -4

echo ""
echo "=========================================="
echo "Report generated successfully."
echo "=========================================="
