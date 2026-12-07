#!/bin/bash
export DOTNET_ROLL_FORWARD=Major

BUG_DIR="./coverage_data/bug_1"
mkdir -p "$BUG_DIR"
find . -type d -name "TestResults" -exec rm -rf {} +

# 1. Extract fully qualified test method names
dotnet test --no-build --list-tests | grep -E '^\s+[A-Za-z0-9_]+\.' | awk '{print $1}' > test_list.txt
echo "Found $(wc -l < test_list.txt) tests in test_list.txt"

i=1
while IFS= read -r testname; do
    [ -z "$testname" ] && continue
    find . -type d -name "TestResults" -exec rm -rf {} +
    
    # Run single test with coverage
    dotnet test --no-build --filter "FullyQualifiedName=$testname" --collect:"XPlat Code Coverage" > /dev/null 2>&1
    EXIT_CODE=$?
    
    # Search anywhere under current directory for the generated XML
    XML_FILE=$(find . -name "coverage.cobertura.xml" | head -n 1)
    if [ -f "$XML_FILE" ]; then
        if [ $EXIT_CODE -eq 0 ]; then
            cp "$XML_FILE" "$BUG_DIR/pass_${i}.xml"
        else
            cp "$XML_FILE" "$BUG_DIR/fail_${i}.xml"
        fi
    fi
    ((i++))
done < test_list.txt

echo "Done! Collected $(ls "$BUG_DIR"/fail_*.xml 2>/dev/null | wc -l) failing and $(ls "$BUG_DIR"/pass_*.xml 2>/dev/null | wc -l) passing spectra."