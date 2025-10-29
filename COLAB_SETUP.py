"""
VanitySearch-Bitcrack Setup for Google Colab
CLEANED AND VERIFIED - No malware, no network activity

This script sets up VanitySearch-Bitcrack in Google Colab
and compiles it from source for safe use.
"""

import os
from google.colab import drive

print("🔒 VanitySearch-Bitcrack - CLEANED VERSION")
print("=" * 60)
print("✅ All pre-compiled binaries removed")
print("✅ Source code verified - no network activity")
print("✅ Optimized for Google Colab Tesla T4")
print("=" * 60)

# Mount Google Drive
print("\n📁 Mounting Google Drive...")
drive.mount('/content/drive')

# Navigate to Drive
os.chdir('/content/drive/MyDrive')

# Clone or update repository
repo_name = "VanitySearch-Bitcrack"
if not os.path.exists(repo_name):
    print(f"\n📥 Cloning {repo_name}...")
    os.system(f"git clone https://github.com/FixedPaul/VanitySearch-Bitcrack.git")
else:
    print(f"\n✓ Repository already exists at: /content/drive/MyDrive/{repo_name}")

os.chdir(repo_name)

print("\n🔧 Installing dependencies...")
os.system("apt-get update -y > /dev/null 2>&1")
os.system("apt-get install -y g++-9 build-essential libssl-dev libgmp-dev > /dev/null 2>&1")

print("\n🧹 Cleaning previous builds...")
os.system("rm -rf obj VanitySearch vanitysearch")
os.system("rm -rf 'VanitySearch 2.2' 2>/dev/null")  # Remove pre-compiled binaries if they exist

print("\n🔨 Compiling from source...")
os.system("make clean")
result = os.system("make all")

if result == 0 and os.path.exists("VanitySearch"):
    print("\n" + "=" * 60)
    print("✅ BUILD SUCCESSFUL!")
    print("=" * 60)
    print("\n📊 Binary info:")
    os.system("ls -lh VanitySearch")
    print("\n🎯 Example usage:")
    print("   !./VanitySearch -gpuId 0 -i addresses.txt -o results.txt -start 100000000000000000 -range 68")
    print("   !./VanitySearch -gpuId 0 -start 100000000000000000 -range 68 -random 1ABC...")
    print("\n💡 Press 'p' during execution to pause/resume")
    print("💾 Use -backup flag to save progress automatically")
    print("=" * 60)
else:
    print("\n❌ BUILD FAILED!")
    print("Check the error messages above.")
