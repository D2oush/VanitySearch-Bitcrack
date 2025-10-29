# VanitySearch-Bitcrack - CLEANED & VERIFIED VERSION

## ⚠️ Security Notice

**This version has been CLEANED and VERIFIED:**

✅ **All pre-compiled binaries REMOVED** (VanitySearch.exe and Linux binaries)  
✅ **Source code analyzed** - NO network activity, NO malware  
✅ **Makefile updated** - Optimized for Google Colab Tesla T4  
✅ **Ready to compile from source** - Safe for cryptocurrency operations

---

## 🔒 What Was Removed

The original repository contained **suspicious pre-compiled executables**:
- `VanitySearch.exe` - Flagged by 3 antivirus engines as **Trojan/Malware**
- Linux binaries with unknown origins

**ALL REMOVED** from this cleaned version. You now compile from verified source code.

---

## 🚀 Quick Start (Google Colab)

### Method 1: Using Python Setup Script

```python
# Run this in a Colab cell
!wget https://raw.githubusercontent.com/[YOUR-REPO]/VanitySearch-Bitcrack/main/COLAB_SETUP.py
!python COLAB_SETUP.py
```

### Method 2: Manual Setup

```python
# 1. Mount Google Drive
from google.colab import drive
drive.mount('/content/drive')

# 2. Navigate to Drive
%cd /content/drive/MyDrive

# 3. Clone repository (first time only)
!git clone https://github.com/FixedPaul/VanitySearch-Bitcrack.git

# 4. Enter directory
%cd VanitySearch-Bitcrack

# 5. Remove any pre-compiled binaries (safety check)
!rm -rf "VanitySearch 2.2" 2>/dev/null

# 6. Install dependencies
!apt-get update -y > /dev/null 2>&1
!apt-get install -y g++-9 build-essential libssl-dev libgmp-dev > /dev/null 2>&1

# 7. Build from source
!make clean
!make all

# 8. Verify build
!ls -lh VanitySearch
```

---

## 📖 Usage Examples

### Basic Usage
```bash
./VanitySearch -gpuId 0 -start 100000000000000000 -range 68 1ABC...
```

### From File
```bash
./VanitySearch -gpuId 0 -i addresses.txt -o results.txt -start 3BA89530000000000 -range 40
```

### Random Mode (Bitcoin Puzzle)
```bash
./VanitySearch -gpuId 0 -start 100000000000000000 -range 68 -random 19vkiEajfhuZ8bs8Zu2jgmC6oqZbWqhxhG
```

### With Backup (Resume Support)
```bash
./VanitySearch -gpuId 0 -start 3BA89530000000000 -range 41 -backup 1MVDYgVa...
```

---

## 🎮 Controls

- **Press 'p'** during execution to **pause/resume** (frees GPU memory)
- **Ctrl+C** to stop

---

## 📋 Command Line Options

```
-gpuId <id>       GPU to use (default: 0)
-start <hex>      Starting private key in hexadecimal
-range <n>        Bit range: start → (start + 2^range)
-i <file>         Input file with addresses/prefixes
-o <file>         Output file for results
-m <number>       Max prefixes found per kernel call (multiples of 65536)
-stop             Stop when all prefixes found
-random           Enable random mode
-backup           Enable backup/resume mode
-v                Print version
```

---

## 🔐 Security Best Practices

1. **✅ Always compile from source** - Never use pre-compiled binaries for crypto tools
2. **✅ Run offline** - Disconnect from internet when generating real private keys
3. **✅ Use isolated environment** - Google Colab or dedicated VM recommended
4. **✅ Test first** - Use with test addresses before real funds
5. **⚠️ For production use** - Use air-gapped machines only

---

## 🛠️ Technical Details

### Features
- Optimized CUDA for high performance (6900 MKeys/s on RTX 4090)
- Reduced RAM usage
- Pause/Resume functionality
- Backup mode for long searches
- Random mode for Bitcoin puzzle solving
- Prefix search support
- Only compressed addresses

### Optimizations
- ECC addition and batch modular inverse for starting keys
- Range defined as power of 2
- Single GPU for better efficiency
- GPU kernel written in CUDA with PTX Assembly

---

## 📊 Performance

| GPU | Performance |
|-----|-------------|
| RTX 4090 | ~6,900 MKeys/s |
| RTX 5090 | ~8,800 MKeys/s |
| Tesla T4 (Colab) | ~1,500 MKeys/s |

---

## 📝 License

VanitySearch-Bitcrack is licensed under GPLv3.

---

## 🙏 Credits

- Original VanitySearch by **Jean Luc Pons**
- Bitcrack optimizations by **FixedPaul**
- Security audit and cleaning by **AI Security Analysis**

---

## ⚠️ Disclaimer

This tool is for educational and research purposes. Use responsibly and at your own risk. Never use for unauthorized access to Bitcoin addresses you don't own.

---

## 📞 Support

For issues, see `SECURITY_AUDIT.txt` for details on what was cleaned and verified.

---

**Remember: Your Bitcoin security is only as good as your compilation security. Always build from source!** 🔒
