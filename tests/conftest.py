import os

# Run the tests in English whatever the language of the machine, so that
# they check the same messages everywhere. "C" means "no translation".
os.environ["LANGUAGE"] = "C"
