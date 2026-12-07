In this file you will find the instructions for running my project.

Prerequisites
  - .NET SDK (.NET 5.0 or newer; if running on .NET 8/9/10, set DOTNET_ROLL_FORWARD=Major)
  - Python 3.7+ (uses standard libraries only: xml.etree.ElementTree, math, glob, os, collections)
  - Git

Step-by-Step Instructions to Run
  1. Clone the Repository
      >> git clone https://github.com/santoyogi/debugProject.git
      >> cd debugProject
      
  2. Enable .NET Roll-Forward (If Using .NET 6+)
     Because the Skclusive.Mobx.Observable test suite targets .NET 5.0, export the roll-forward variable once in your terminal if you are running a newer .NET runtime:
      >> export DOTNET_ROLL_FORWARD=Major
      
  3. Switch to a Bug Branch
     Each synthetic fault is isolated on its own Git branch (bug-1, bug-2, and bug-3). Check out the branch you want to evaluate:
      >> git checkout bug-1
         (Optional) Inspect the injected fault on that branch:
          >> git diff main src/
          
  4. Run the Test Suite & Generate Coverage Spectra
     Build the solution and run the test suite to verify the failing test(s) and confirm Coverlet generates Cobertura XML output:
      >> dotnet build
      >> dotnet test --no-build --collect:"XPlat Code Coverage"
    To generate individual per-test Cobertura XML spectra (pass_*.xml and fail_*.xml) for SBFL analysis, 
       run the collection script (update BUG_DIR inside collect_spectra.sh to match the active branch, e.g., ./coverage_data/bug_1):
        >> chmod +x collect_spectra.sh
        >> ./collect_spectra.sh
    (Note: Pre-collected Cobertura XML spectra for bug_1, bug_2, and bug_3 are already saved inside ./coverage_data/ so you can run the Ochiai calculation immediately without regenerating them.)
  
  5. Run the Ochiai SBFL Script
     Update the target directory path at the bottom of sbfl_ochiai.py (e.g., "./coverage_data/bug_1", "./coverage_data/bug_2", or "./coverage_data/bug_3") and execute:
        >> python3 sbfl_ochiai.py
     The script outputs the Top-10 ranked methods sorted by their Ochiai suspiciousness score along with failing (ef) and passing (ep) test execution counts.
