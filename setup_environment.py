import re
import subprocess

# Step 1: Ask for Conda environment
env_name = input("Enter the Conda environment name (existing or new): ")

# Check if environment exists
try:
    existing_envs = subprocess.check_output(["conda", "env", "list"]).decode()
    env_exists = any(env_name in line.split() for line in existing_envs.splitlines())
except subprocess.CalledProcessError:
    print("⚠ Could not check Conda environments. Make sure Conda is installed.")
    env_exists = False

if env_exists:
    print(f"✅ Using existing Conda environment: {env_name}")
else:
    print(f"ℹ Environment '{env_name}' does not exist. You can create it later with:")
    print(f"conda create --name {env_name} python=3.11")

# Step 2: Parse .py file for imports
py_file = r"C:\Users\nickl\Documents\vscode\drugs\smiles_ECFP_2\test\RF_ames.py"
with open(py_file, "r") as f:
    content = f.read()

imports = set(re.findall(r"^\s*import (\w+)|^\s*from (\w+)", content, re.MULTILINE))
packages = {pkg for tup in imports for pkg in tup if pkg}

# Step 3: Check installed packages in the selected environment
missing_packages = []

for pkg in packages:
    try:
        # Check inside the environment using conda run
        version_info = subprocess.check_output(
            ["conda", "run", "-n", env_name, "pip", "show", pkg],
            stderr=subprocess.DEVNULL
        ).decode()
    except subprocess.CalledProcessError:
        missing_packages.append(pkg)

# Step 4: Write requirements.txt ONLY with missing packages
if missing_packages:
    with open("requirements.txt", "w") as f:
        f.write("\n".join(missing_packages))
    print("\n✅ requirements.txt created with missing packages:")
    print(", ".join(missing_packages))
    print(f"\nTo install them:\nconda activate {env_name}\npip install -r requirements.txt")
else:
    print("\n✅ All required packages are already installed. No updates needed.")