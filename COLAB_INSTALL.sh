#!/bin/bash
#######################################################
# VanitySearch-Bitcrack Installation Script
# For Google Colab with Tesla T4 GPU
#######################################################

echo "🔧 Installing VanitySearch-Bitcrack for Google Colab..."

# Update system
echo "📦 Updating system packages..."
apt-get update -y > /dev/null 2>&1

# Install dependencies
echo "📦 Installing build dependencies..."
apt-get install -y g++-9 build-essential libssl-dev libgmp-dev > /dev/null 2>&1

# Clean previous builds
echo "🧹 Cleaning previous builds..."
rm -rf obj VanitySearch vanitysearch

# Create object directory
mkdir -p obj/GPU obj/hash

# Build the project
echo "🔨 Building VanitySearch-Bitcrack..."
make clean
make all

# Check if build was successful
if [ -f "VanitySearch" ]; then
    echo "✅ Build successful!"
    echo ""
    echo "🎯 Usage example:"
    echo "   ./VanitySearch -gpuId 0 -start 100000000000000000 -range 68 -random 19vkiEajfhuZ8bs8Zu2jgmC6oqZbWqhxhG"
    echo ""
    ls -lh VanitySearch
else
    echo "❌ Build failed! Check for errors above."
    exit 1
fi
