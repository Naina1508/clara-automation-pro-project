
#!/bin/bash

echo "STEP 1 extracting demo calls"
cd scripts
python extract_demo.py

echo "STEP 2 generating agent config"
python agent_generator.py

echo "STEP 3 applying onboarding updates"
python process_onboarding.py

echo "pipeline complete"
